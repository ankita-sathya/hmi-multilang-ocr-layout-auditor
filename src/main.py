import json

def detect_truncated_text(text: str, max_width: int) -> bool:
    """Check if text is truncated."""
    return len(text) > max_width

def detect_overlapping_boxes(boxes: list) -> bool:
    """Check if bounding boxes overlap."""
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            if boxes[i][0] < boxes[j][2] and boxes[i][2] > boxes[j][0] and boxes[i][1] < boxes[j][3] and boxes[i][3] > boxes[j][1]:
                return True
    return False

def analyze_layout(boxes: list, texts: list, max_width: int) -> dict:
    """Analyze HMI layout for text clipping and overlapping."""
    results = {
        "truncated_texts": [i for i, text in enumerate(texts) if detect_truncated_text(text, max_width)],
        "overlapping_boxes": detect_overlapping_boxes(boxes)
    }
    return results

def demo() -> dict:
    """Run analysis on sample data."""
    boxes = [[10, 10, 50, 50], [60, 60, 100, 100], [10, 10, 100, 100]]
    texts = ["Hello", "World", "Truncated"]
    max_width = 40
    return analyze_layout(boxes, texts, max_width)

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
