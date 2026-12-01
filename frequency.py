{
  "nbformat": 4,
  "nbformat_minor": 0,
  "metadata": {
    "colab": {
      "provenance": [],
      "authorship_tag": "ABX9TyOPe6S1mNG+m4waTpMJnT19",
      "include_colab_link": true
    },
    "kernelspec": {
      "name": "python3",
      "display_name": "Python 3"
    },
    "language_info": {
      "name": "python"
    }
  },
  "cells": [
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "view-in-github",
        "colab_type": "text"
      },
      "source": [
        "<a href=\"https://colab.research.google.com/github/ahir2711/-my-first-project/blob/main/frequency.py\" target=\"_parent\"><img src=\"https://colab.research.google.com/assets/colab-badge.svg\" alt=\"Open In Colab\"/></a>"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": 1,
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "SXR-YXj4rH0M",
        "outputId": "84fea7e5-0b7f-432d-a9e3-9a2af57a59c2"
      },
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Frequency: {'python': 3, 'java': 2, 'c++': 1, 'go': 1}\n",
            "Python: 3\n",
            "Ruby (not found): 0\n",
            "\n",
            "Unique Words: ['python', 'java', 'c++', 'go']\n",
            "Unique Count: 4\n",
            "Unique Marks: [90, 92, 85, 78]\n",
            "\n",
            "--- Keys ---\n",
            "['Ahir', 'Rahul', 'Priya']\n",
            "\n",
            "--- Items ---\n",
            "Ahir -> {'age': 21, 'marks': 85, 'city': 'Ahmedabad'}\n",
            "Rahul -> {'age': 22, 'marks': 92, 'city': 'Surat'}\n",
            "Priya -> {'age': 20, 'marks': 78, 'city': 'Rajkot'}\n",
            "\n",
            "--- Marks using get() ---\n",
            "Ahir : 85\n",
            "Rahul : 92\n",
            "Priya : 78\n"
          ]
        }
      ],
      "source": [
        "# frequency.py\n",
        "\n",
        "# 1. Frequency Counter using get()\n",
        "words = [\"python\", \"java\", \"python\", \"c++\", \"java\", \"python\", \"go\"]\n",
        "\n",
        "frequency = {}\n",
        "for word in words:\n",
        "    frequency[word] = frequency.get(word, 0) + 1\n",
        "\n",
        "print(\"Frequency:\", frequency)\n",
        "print(\"Python:\", frequency.get(\"python\"))\n",
        "print(\"Ruby (not found):\", frequency.get(\"ruby\", 0))\n",
        "\n",
        "# 2. Unique Values\n",
        "print(\"\\nUnique Words:\", list(frequency.keys()))\n",
        "print(\"Unique Count:\", len(frequency))\n",
        "\n",
        "marks = [85, 92, 85, 78, 92, 90]\n",
        "print(\"Unique Marks:\", list(set(marks)))\n",
        "\n",
        "# 3. Nested Records using keys() and items()\n",
        "students = {\n",
        "    \"Ahir\": {\"age\": 21, \"marks\": 85, \"city\": \"Ahmedabad\"},\n",
        "    \"Rahul\": {\"age\": 22, \"marks\": 92, \"city\": \"Surat\"},\n",
        "    \"Priya\": {\"age\": 20, \"marks\": 78, \"city\": \"Rajkot\"}\n",
        "}\n",
        "\n",
        "print(\"\\n--- Keys ---\")\n",
        "print(list(students.keys()))\n",
        "\n",
        "print(\"\\n--- Items ---\")\n",
        "for name, details in students.items():\n",
        "    print(f\"{name} -> {details}\")\n",
        "\n",
        "print(\"\\n--- Marks using get() ---\")\n",
        "for name in students.keys():\n",
        "    print(name, \":\", students[name].get(\"marks\"))"
      ]
    }
  ]
}