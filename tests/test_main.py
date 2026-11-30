from src.main import detect_truncated_text, detect_overlapping_boxes, analyze_layout, demo

def test_detect_truncated_text():
    assert detect_truncated_text("Hello", 4) == True
    assert detect_truncated_text("Hello", 5) == False

def test_detect_overlapping_boxes():
    assert detect_overlapping_boxes([[10, 10, 50, 50], [60, 60, 100, 100], [10, 10, 100, 100]]) == True
    assert detect_overlapping_boxes([[10, 10, 50, 50], [60, 60, 100, 100], [100, 100, 150, 150]]) == False

def test_analyze_layout():
    result = analyze_layout([[10, 10, 50, 50], [60, 60, 100, 100], [10, 10, 100, 100]], ["Hello", "World", "Truncated"], 40)
    assert result == {"overlapping_boxes": True, "truncated_texts": []}

def test_demo():
    result = demo()
    assert result == {"overlapping_boxes": True, "truncated_texts": []}
