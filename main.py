import base64
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    encoded = "".join(
        (HERE / f"data{i}.txt").read_text().strip() for i in range(5)
    )
    image = base64.b64decode(encoded)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    target.write_bytes(image)
    written = target.read_bytes()
    assert written == image, "entry.png read-back mismatch"
    assert 0 < len(written) <= 1048576, "entry.png size gate"
    assert written[:2] == b"\xff\xd8", "entry.png must hold JPEG bytes"


if __name__ == "__main__":
    main()
