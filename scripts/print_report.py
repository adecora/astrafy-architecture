"""Print Quarto's self-contained HTML with the report's landscape page rules."""

import subprocess
import tempfile
from html.parser import HTMLParser
from pathlib import Path


class ReportMetadata(HTMLParser):
    def __init__(self):
        super().__init__()
        self.fields = {}
        self.in_title = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "title":
            self.in_title = True
        if tag == "meta" and attrs.get("name") in {"author", "subject", "keywords"}:
            self.fields[attrs["name"].title()] = attrs.get("content", "")

    def handle_data(self, data):
        if self.in_title:
            self.fields["Title"] = data

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False


output = Path("output").resolve()
report = output / "thc-architecture.pdf"
html = output / "index.html"
metadata = ReportMetadata()
metadata.feed(html.read_text().split("</head>", 1)[0])
with tempfile.TemporaryDirectory(dir=output) as temp:
    pdf = Path(temp) / report.name
    subprocess.run(
        [
            "chromium",
            "--headless",
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--user-data-dir={temp}/profile",
            f"--print-to-pdf={pdf}",
            html.as_uri(),
        ],
        check=True,
    )
    tags = []
    xmp = {
        "Title": "Title",
        "Author": "Creator",
        "Subject": "Description",
        "Keywords": "Subject",
    }
    for field, value in metadata.fields.items():
        if value:
            tags.extend([f"-PDF:{field}={value}", f"-XMP-dc:{xmp[field]}={value}"])
    subprocess.run(["exiftool", "-overwrite_original", *tags, pdf], check=True)
    pdf.replace(report)
print(f"PDF: {report}")
