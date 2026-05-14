from PIL import Image, ImageChops, ImageEnhance
import matplotlib.pyplot as plt
import os


def generate_ela(image_path):

    qualities = [100, 92, 84, 76, 68, 60, 52, 44, 36]

    original = Image.open(image_path).convert("RGB")

    fig, axes = plt.subplots(3, 3, figsize=(10, 10))

    for i, quality in enumerate(qualities):

        temp_path = "temp.jpg"

        # Save compressed image
        original.save(temp_path, "JPEG", quality=quality)

        compressed = Image.open(temp_path)

        # Difference
        diff = ImageChops.difference(original, compressed)

        # Enhance difference
        enhancer = ImageEnhance.Brightness(diff)

        diff = enhancer.enhance(20)

        ax = axes[i // 3, i % 3]

        ax.imshow(diff)

        ax.set_title(f"q: {quality}")

        ax.axis("off")

    plt.tight_layout()

    save_path = "app/static/uploads/ela_result.jpg"

    plt.savefig(save_path)

    plt.close()

    # Remove temp file
    if os.path.exists(temp_path):
        os.remove(temp_path)

    return "/static/uploads/ela_result.jpg"