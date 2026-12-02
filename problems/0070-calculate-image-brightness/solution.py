
def calculate_brightness(img):
    # Write your code here
    try:
        terms = 0
        totalBrightness = 0
        for i in range(0, len(img)):
            for j in range(0, len(img[0])):
                terms+=1
                if img[i][j] > 255:
                    return -1
                totalBrightness += img[i][j]
        return totalBrightness/terms
    except:
        return -1
    else:
        return -1
