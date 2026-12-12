"""flet-tools の拡張を並べた試しのアプリ。部品が画面に出たら、その印を標準出力と CHECK_APP_LOG に書く。

左に flet-gpumap の GpuField(小さな格子)、右に flet-printing の PdfPreview(1 ページの PDF)。
Printing のサービスも足す。新しい拡張を足したら、ここにも並べ、checks/check.py の APP_MARKS に印を足す。
"""
import os
import struct

import flet as ft
from flet_gpumap import GpuField, GpuFrame
from flet_printing import PdfPreview, Printing


def mark(text: str) -> None:
    print("CHECK_APP", text, flush=True)
    log = os.environ.get("CHECK_APP_LOG")
    if log:
        with open(log, "a", encoding="utf-8") as f:
            f.write(text + "\n")


def tiny_pdf() -> bytes:
    """1 ページに「flet-printing」と書いただけの PDF。"""
    stream = b"BT /F1 24 Tf 20 40 Td (flet-printing) Tj ET"
    objs = [b"<< /Type /Catalog /Pages 2 0 R >>",
            b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
            b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 200 100] /Contents 4 0 R "
            b"/Resources << /Font << /F1 5 0 R >> >> >>",
            b"<< /Length %d >>\nstream\n" % len(stream) + stream + b"\nendstream",
            b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>"]
    out = bytearray(b"%PDF-1.4\n")
    offsets = []
    for i, obj in enumerate(objs, 1):
        offsets.append(len(out))
        out += b"%d 0 obj\n" % i + obj + b"\nendobj\n"
    xref = len(out)
    out += b"xref\n0 %d\n0000000000 65535 f \n" % (len(objs) + 1)
    for off in offsets:
        out += b"%010d 00000 n \n" % off
    out += b"trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n" % (len(objs) + 1, xref)
    return bytes(out)


def main(page: ft.Page):
    page.title = "check-app"
    page.services.append(Printing())
    nx, ny = 8, 6
    # 値を西から東へ 0 から 1 に。RG に 16 bit、A=255 で値あり
    scalar = b"".join(struct.pack(">H", int(65535 * (i % nx) / (nx - 1))) + b"\x00\xff"
                      for i in range(nx * ny))
    lut = b"".join(bytes([i, 64, 255 - i, 255]) for i in range(256))
    field = GpuField(
        nx=nx, ny=ny, lon0=130, lat0=40, dlon=2, dlat=2, center_lon=137, center_lat=35,
        px_per_deg=20, vmin=0, vmax=1, lut=lut, label="check", show_particles=False, particles=0,
        frames=[GpuFrame(index=0, scalar=scalar)], expand=True,
        on_ready=lambda e: mark("gpumap ready"),
    )
    page.add(ft.Row([ft.Container(field, expand=True),
                     ft.Container(PdfPreview(src=tiny_pdf(), expand=True), expand=True)],
                    expand=True))
    mark("page built")


ft.run(main)
