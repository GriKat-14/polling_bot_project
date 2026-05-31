import matplotlib.pyplot as plt


def create_chart(data, filename="result.png"):
    labels = [x["option_text"] for x in data]
    values = [x["vote_count"] for x in data]

    plt.figure()
    plt.bar(labels, values)

    plt.xticks(rotation=30)
    plt.tight_layout()

    plt.savefig(filename)
    plt.close()

    return filename