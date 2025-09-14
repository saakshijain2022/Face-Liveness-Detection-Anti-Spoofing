from ultralytics import YOLO

model = YOLO("yolov8n.pt")


def main():
    model.train(data="Dataset/SplitData/data.yaml", epochs=3)


# training - on yaml with epochs -
# epochs - a complete pass through a training dataset. It's a fundamental concept that helps models learn and improve their accuracy.

if __name__ == "__main__":
    main()
