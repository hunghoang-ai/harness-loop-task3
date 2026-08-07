import pytest
from PIL import Image

from asciiart.cli import choose_image_path, main
from asciiart.converter import image_to_ascii


@pytest.fixture
def sample_png(tmp_path):
    path = tmp_path / "pic.png"
    Image.new("RGB", (8, 8), color=(120, 200, 50)).save(path)
    return path


def test_main_with_cli_path_arg_never_calls_dialog():
    def dialog_should_not_be_called():
        pytest.fail("dialog should not be called when a path is given on the command line")

    result = main(["/tmp/pic.png"], dialog=dialog_should_not_be_called)

    assert isinstance(result, int)


def test_main_without_path_falls_back_to_dialog_result(monkeypatch):
    recorded = {}

    def fake_image_to_ascii(path, **kwargs):
        recorded["path"] = path
        recorded["kwargs"] = kwargs
        return "fake ascii art"

    monkeypatch.setattr("asciiart.cli.image_to_ascii", fake_image_to_ascii)

    result = main([], dialog=lambda: "/tmp/pic.png")

    assert recorded["path"] == "/tmp/pic.png"
    assert result == 0


def test_choose_image_path_normalizes_empty_string_to_none():
    assert choose_image_path(dialog=lambda: "") is None


def test_main_cancelled_dialog_returns_nonzero_and_skips_conversion(monkeypatch):
    def image_to_ascii_should_not_be_called(*args, **kwargs):
        pytest.fail("image_to_ascii should not be called when the dialog is cancelled")

    monkeypatch.setattr("asciiart.cli.image_to_ascii", image_to_ascii_should_not_be_called)

    result = main([], dialog=lambda: "")

    assert result != 0


def test_main_happy_path_prints_ascii_art(sample_png, capsys):
    expected = image_to_ascii(str(sample_png))

    result = main([str(sample_png)])

    captured = capsys.readouterr()
    assert result == 0
    assert captured.out == expected + "\n"


def test_main_width_flag_overrides_default_width(sample_png, capsys):
    expected = image_to_ascii(str(sample_png), width=20)

    result = main([str(sample_png), "--width", "20"])

    captured = capsys.readouterr()
    assert result == 0
    assert captured.out == expected + "\n"


def test_main_missing_file_reports_error_without_raising(capsys):
    result = main(["/definitely/does/not/exist.png"])

    captured = capsys.readouterr()
    assert result != 0
    assert captured.err.strip() != ""


def test_choose_image_path_uses_real_dialog_restricted_to_image_extensions(monkeypatch):
    calls = []

    def fake_askopenfilename(**kwargs):
        calls.append(kwargs)
        return "/fake/chosen/image.png"

    monkeypatch.setattr("tkinter.filedialog.askopenfilename", fake_askopenfilename)

    result = choose_image_path()

    assert result == "/fake/chosen/image.png"
    assert len(calls) == 1
    filetypes_repr = str(calls[0]).lower()
    for ext in ("png", "jpg", "jpeg", "bmp", "gif"):
        assert ext in filetypes_repr
