#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI开发核心库 - OpenCV计算机视觉

本文件介绍OpenCV在计算机视觉和AI中的应用，包括：
图像处理、特征检测、对象识别、视频分析、深度学习集成等
"""

# 检查OpenCV安装
try:
    import cv2
    import numpy as np
    import matplotlib.pyplot as plt
    from sklearn.cluster import KMeans
    import os
    print(f"✅ OpenCV版本: {cv2.__version__}")
    print(f"✅ 所有依赖库导入成功")
except ImportError as e:
    print(f"❌ 缺少必要的库: {e}")
    print("请安装: pip install opencv-python matplotlib scikit-learn")
    print("注意：某些功能可能需要额外安装 opencv-contrib-python")
    exit(1)

print("="*70)
print("OpenCV计算机视觉在AI中的应用")
print("="*70)

# 设置matplotlib显示中文
plt.rcParams['font.sans-serif'] = ['Arial', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

# 1. 基础图像操作
print("\n1. 基础图像操作")
print("-" * 50)

def basic_image_operations():
    """基础图像操作示例"""
    
    # 创建示例图像
    def create_sample_images():
        """创建示例图像"""
        # 创建彩色渐变图像
        height, width = 300, 400
        gradient_img = np.zeros((height, width, 3), dtype=np.uint8)
        
        for i in range(height):
            for j in range(width):
                gradient_img[i, j] = [int(255 * i / height), 
                                    int(255 * j / width), 
                                    int(255 * (i + j) / (height + width))]
        
        # 创建几何图形图像
        shapes_img = np.zeros((400, 400, 3), dtype=np.uint8)
        
        # 绘制圆形
        cv2.circle(shapes_img, (100, 100), 50, (0, 255, 0), -1)
        
        # 绘制矩形
        cv2.rectangle(shapes_img, (200, 50), (350, 150), (255, 0, 0), -1)
        
        # 绘制三角形
        triangle_pts = np.array([[200, 200], [300, 350], [100, 350]], np.int32)
        cv2.fillPoly(shapes_img, [triangle_pts], (0, 0, 255))
        
        # 添加文字
        cv2.putText(shapes_img, 'OpenCV Demo', (50, 380), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        
        return gradient_img, shapes_img
    
    gradient_img, shapes_img = create_sample_images()
    
    # 图像基础操作
    fig, axes = plt.subplots(3, 4, figsize=(16, 12))
    fig.suptitle('OpenCV基础图像操作', fontsize=16, fontweight='bold')
    
    # 1. 原图
    axes[0, 0].imshow(cv2.cvtColor(shapes_img, cv2.COLOR_BGR2RGB))
    axes[0, 0].set_title('原始图像')
    axes[0, 0].axis('off')
    
    # 2. 灰度转换
    gray_img = cv2.cvtColor(shapes_img, cv2.COLOR_BGR2GRAY)
    axes[0, 1].imshow(gray_img, cmap='gray')
    axes[0, 1].set_title('灰度图像')
    axes[0, 1].axis('off')
    
    # 3. 图像缩放
    resized_img = cv2.resize(shapes_img, (200, 200))
    axes[0, 2].imshow(cv2.cvtColor(resized_img, cv2.COLOR_BGR2RGB))
    axes[0, 2].set_title('图像缩放 (200x200)')
    axes[0, 2].axis('off')
    
    # 4. 图像旋转
    rows, cols = shapes_img.shape[:2]
    rotation_matrix = cv2.getRotationMatrix2D((cols/2, rows/2), 45, 1)
    rotated_img = cv2.warpAffine(shapes_img, rotation_matrix, (cols, rows))
    axes[0, 3].imshow(cv2.cvtColor(rotated_img, cv2.COLOR_BGR2RGB))
    axes[0, 3].set_title('图像旋转 (45度)')
    axes[0, 3].axis('off')
    
    # 5. 图像模糊
    blurred_img = cv2.GaussianBlur(shapes_img, (15, 15), 0)
    axes[1, 0].imshow(cv2.cvtColor(blurred_img, cv2.COLOR_BGR2RGB))
    axes[1, 0].set_title('高斯模糊')
    axes[1, 0].axis('off')
    
    # 6. 边缘检测
    edges = cv2.Canny(gray_img, 50, 150)
    axes[1, 1].imshow(edges, cmap='gray')
    axes[1, 1].set_title('Canny边缘检测')
    axes[1, 1].axis('off')
    
    # 7. 形态学操作 - 开运算
    kernel = np.ones((5, 5), np.uint8)
    opening = cv2.morphologyEx(gray_img, cv2.MORPH_OPEN, kernel)
    axes[1, 2].imshow(opening, cmap='gray')
    axes[1, 2].set_title('形态学开运算')
    axes[1, 2].axis('off')
    
    # 8. 直方图均衡化
    equalized = cv2.equalizeHist(gray_img)
    axes[1, 3].imshow(equalized, cmap='gray')
    axes[1, 3].set_title('直方图均衡化')
    axes[1, 3].axis('off')
    
    # 9. 颜色空间转换 - HSV
    hsv_img = cv2.cvtColor(shapes_img, cv2.COLOR_BGR2HSV)
    axes[2, 0].imshow(hsv_img)
    axes[2, 0].set_title('HSV颜色空间')
    axes[2, 0].axis('off')
    
    # 10. 二值化
    _, binary_img = cv2.threshold(gray_img, 127, 255, cv2.THRESH_BINARY)
    axes[2, 1].imshow(binary_img, cmap='gray')
    axes[2, 1].set_title('二值化处理')
    axes[2, 1].axis('off')
    
    # 11. 轮廓检测
    contours, _ = cv2.findContours(binary_img, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    contour_img = shapes_img.copy()
    cv2.drawContours(contour_img, contours, -1, (0, 255, 255), 2)
    axes[2, 2].imshow(cv2.cvtColor(contour_img, cv2.COLOR_BGR2RGB))
    axes[2, 2].set_title('轮廓检测')
    axes[2, 2].axis('off')
    
    # 12. 图像梯度
    sobelx = cv2.Sobel(gray_img, cv2.CV_64F, 1, 0, ksize=3)
    sobely = cv2.Sobel(gray_img, cv2.CV_64F, 0, 1, ksize=3)
    gradient_magnitude = np.sqrt(sobelx**2 + sobely**2)
    axes[2, 3].imshow(gradient_magnitude, cmap='gray')
    axes[2, 3].set_title('Sobel梯度')
    axes[2, 3].axis('off')
    
    plt.tight_layout()
    plt.savefig('opencv_basic_operations.png', dpi=300, bbox_inches='tight')
    print("✅ 基础图像操作示例已保存为 opencv_basic_operations.png")
    plt.show()
    plt.close()

# 运行基础图像操作
basic_image_operations()

# 2. 特征检测和描述
print("\n2. 特征检测和描述")
print("-" * 50)

def feature_detection_demo():
    """特征检测演示"""
    
    # 创建包含特征的测试图像
    test_img = np.zeros((400, 600, 3), dtype=np.uint8)
    
    # 添加一些几何特征
    # 正方形
    cv2.rectangle(test_img, (50, 50), (150, 150), (255, 255, 255), -1)
    cv2.rectangle(test_img, (70, 70), (130, 130), (0, 0, 0), -1)
    
    # 圆形
    cv2.circle(test_img, (300, 100), 50, (255, 255, 255), -1)
    cv2.circle(test_img, (300, 100), 30, (0, 0, 0), -1)
    
    # 三角形
    triangle = np.array([[450, 50], [550, 50], [500, 150]], np.int32)
    cv2.fillPoly(test_img, [triangle], (255, 255, 255))
    
    # 添加一些线条
    for i in range(5):
        y = 250 + i * 20
        cv2.line(test_img, (50, y), (550, y), (255, 255, 255), 2)
    
    gray_img = cv2.cvtColor(test_img, cv2.COLOR_BGR2GRAY)
    
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    fig.suptitle('OpenCV特征检测方法对比', fontsize=16, fontweight='bold')
    
    # 1. 原图
    axes[0, 0].imshow(cv2.cvtColor(test_img, cv2.COLOR_BGR2RGB))
    axes[0, 0].set_title('原始测试图像')
    axes[0, 0].axis('off')
    
    # 2. Harris角点检测
    harris_corners = cv2.cornerHarris(gray_img, 2, 3, 0.04)
    harris_img = test_img.copy()
    harris_img[harris_corners > 0.01 * harris_corners.max()] = [0, 0, 255]
    axes[0, 1].imshow(cv2.cvtColor(harris_img, cv2.COLOR_BGR2RGB))
    axes[0, 1].set_title('Harris角点检测')
    axes[0, 1].axis('off')
    
    # 3. Shi-Tomasi角点检测
    corners = cv2.goodFeaturesToTrack(gray_img, 100, 0.01, 10)
    shi_tomasi_img = test_img.copy()
    if corners is not None:
        corners = np.int0(corners)
        for corner in corners:
            x, y = corner.ravel()
            cv2.circle(shi_tomasi_img, (x, y), 3, (0, 255, 0), -1)
    
    axes[0, 2].imshow(cv2.cvtColor(shi_tomasi_img, cv2.COLOR_BGR2RGB))
    axes[0, 2].set_title('Shi-Tomasi角点检测')
    axes[0, 2].axis('off')
    
    # 4. SIFT特征检测 (如果可用)
    try:
        sift = cv2.SIFT_create()
        keypoints_sift, descriptors_sift = sift.detectAndCompute(gray_img, None)
        sift_img = cv2.drawKeypoints(test_img, keypoints_sift, None, 
                                    flags=cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)
        axes[1, 0].imshow(cv2.cvtColor(sift_img, cv2.COLOR_BGR2RGB))
        axes[1, 0].set_title(f'SIFT特征点 ({len(keypoints_sift)}个)')
        print(f"  检测到 {len(keypoints_sift)} 个SIFT特征点")
    except:
        axes[1, 0].text(0.5, 0.5, 'SIFT不可用\n需要opencv-contrib-python', 
                       ha='center', va='center', transform=axes[1, 0].transAxes)
        axes[1, 0].set_title('SIFT特征检测')
    axes[1, 0].axis('off')
    
    # 5. ORB特征检测
    orb = cv2.ORB_create(nfeatures=100)
    keypoints_orb, descriptors_orb = orb.detectAndCompute(gray_img, None)
    orb_img = cv2.drawKeypoints(test_img, keypoints_orb, None, color=(0, 255, 0))
    axes[1, 1].imshow(cv2.cvtColor(orb_img, cv2.COLOR_BGR2RGB))
    axes[1, 1].set_title(f'ORB特征点 ({len(keypoints_orb)}个)')
    axes[1, 1].axis('off')
    print(f"  检测到 {len(keypoints_orb)} 个ORB特征点")
    
    # 6. 霍夫变换检测直线
    edges = cv2.Canny(gray_img, 50, 150, apertureSize=3)
    lines = cv2.HoughLines(edges, 1, np.pi/180, threshold=100)
    hough_img = test_img.copy()
    
    if lines is not None:
        for line in lines:
            rho, theta = line[0]
            a = np.cos(theta)
            b = np.sin(theta)
            x0 = a * rho
            y0 = b * rho
            x1 = int(x0 + 1000 * (-b))
            y1 = int(y0 + 1000 * (a))
            x2 = int(x0 - 1000 * (-b))
            y2 = int(y0 - 1000 * (a))
            cv2.line(hough_img, (x1, y1), (x2, y2), (0, 255, 0), 2)
    
    axes[1, 2].imshow(cv2.cvtColor(hough_img, cv2.COLOR_BGR2RGB))
    axes[1, 2].set_title(f'霍夫变换检测直线')
    axes[1, 2].axis('off')
    
    plt.tight_layout()
    plt.savefig('opencv_feature_detection.png', dpi=300, bbox_inches='tight')
    print("✅ 特征检测示例已保存为 opencv_feature_detection.png")
    plt.show()
    plt.close()

# 运行特征检测演示
feature_detection_demo()

# 3. 图像分割和聚类
print("\n3. 图像分割和聚类")
print("-" * 50)

def image_segmentation_demo():
    """图像分割演示"""
    
    # 创建复杂的测试图像
    test_img = np.zeros((300, 400, 3), dtype=np.uint8)
    
    # 创建不同区域
    # 背景
    test_img[:, :] = (50, 50, 100)
    
    # 前景对象
    cv2.circle(test_img, (100, 100), 60, (200, 100, 100), -1)
    cv2.rectangle(test_img, (200, 50), (350, 150), (100, 200, 100), -1)
    cv2.ellipse(test_img, (150, 220), (80, 40), 0, 0, 360, (100, 100, 200), -1)
    
    # 添加噪声
    noise = np.random.normal(0, 10, test_img.shape).astype(np.uint8)
    test_img = cv2.add(test_img, noise)
    
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    fig.suptitle('OpenCV图像分割技术', fontsize=16, fontweight='bold')
    
    # 1. 原图
    axes[0, 0].imshow(cv2.cvtColor(test_img, cv2.COLOR_BGR2RGB))
    axes[0, 0].set_title('原始图像')
    axes[0, 0].axis('off')
    
    # 2. K-means颜色聚类
    data = test_img.reshape((-1, 3))
    data = np.float32(data)
    
    # 应用K-means
    criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 20, 1.0)
    k = 4
    _, labels, centers = cv2.kmeans(data, k, None, criteria, 10, cv2.KMEANS_RANDOM_CENTERS)
    
    # 转换回图像
    centers = np.uint8(centers)
    segmented_img = centers[labels.flatten()]
    segmented_img = segmented_img.reshape(test_img.shape)
    
    axes[0, 1].imshow(cv2.cvtColor(segmented_img, cv2.COLOR_BGR2RGB))
    axes[0, 1].set_title(f'K-means聚类 (k={k})')
    axes[0, 1].axis('off')
    
    # 3. 基于阈值的分割
    gray_img = cv2.cvtColor(test_img, cv2.COLOR_BGR2GRAY)
    _, thresh_img = cv2.threshold(gray_img, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    
    axes[0, 2].imshow(thresh_img, cmap='gray')
    axes[0, 2].set_title('Otsu阈值分割')
    axes[0, 2].axis('off')
    
    # 4. Watershed分割
    # 距离变换
    dist_transform = cv2.distanceTransform(thresh_img, cv2.DIST_L2, 5)
    _, sure_fg = cv2.threshold(dist_transform, 0.7 * dist_transform.max(), 255, 0)
    
    # 寻找未知区域
    sure_fg = np.uint8(sure_fg)
    kernel = np.ones((3, 3), np.uint8)
    sure_bg = cv2.dilate(thresh_img, kernel, iterations=3)
    unknown = cv2.subtract(sure_bg, sure_fg)
    
    # 标记
    _, markers = cv2.connectedComponents(sure_fg)
    markers = markers + 1
    markers[unknown == 255] = 0
    
    # 应用Watershed
    watershed_img = test_img.copy()
    markers = cv2.watershed(watershed_img, markers)
    watershed_img[markers == -1] = [255, 0, 0]
    
    axes[1, 0].imshow(cv2.cvtColor(watershed_img, cv2.COLOR_BGR2RGB))
    axes[1, 0].set_title('Watershed分割')
    axes[1, 0].axis('off')
    
    # 5. GrabCut分割
    grabcut_img = test_img.copy()
    mask = np.zeros(gray_img.shape[:2], np.uint8)
    
    # 定义前景区域
    bgd_model = np.zeros((1, 65), np.float64)
    fgd_model = np.zeros((1, 65), np.float64)
    
    # 定义矩形（前景的大致区域）
    rect = (50, 50, 250, 200)
    cv2.grabCut(grabcut_img, mask, rect, bgd_model, fgd_model, 5, cv2.GC_INIT_WITH_RECT)
    
    # 修改mask
    mask2 = np.where((mask == 2) | (mask == 0), 0, 1).astype('uint8')
    grabcut_result = test_img * mask2[:, :, np.newaxis]
    
    axes[1, 1].imshow(cv2.cvtColor(grabcut_result, cv2.COLOR_BGR2RGB))
    axes[1, 1].set_title('GrabCut分割')
    axes[1, 1].axis('off')
    
    # 6. 轮廓分析
    contours, _ = cv2.findContours(thresh_img, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    contour_img = test_img.copy()
    
    # 绘制轮廓并计算属性
    for i, contour in enumerate(contours):
        if cv2.contourArea(contour) > 500:  # 过滤小轮廓
            # 绘制轮廓
            cv2.drawContours(contour_img, [contour], -1, (0, 255, 0), 2)
            
            # 计算轮廓中心
            M = cv2.moments(contour)
            if M["m00"] != 0:
                cx = int(M["m10"] / M["m00"])
                cy = int(M["m01"] / M["m00"])
                cv2.circle(contour_img, (cx, cy), 5, (255, 0, 0), -1)
                
                # 添加面积标签
                area = cv2.contourArea(contour)
                cv2.putText(contour_img, f'A:{int(area)}', (cx-20, cy-10), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    
    axes[1, 2].imshow(cv2.cvtColor(contour_img, cv2.COLOR_BGR2RGB))
    axes[1, 2].set_title('轮廓分析')
    axes[1, 2].axis('off')
    
    plt.tight_layout()
    plt.savefig('opencv_image_segmentation.png', dpi=300, bbox_inches='tight')
    print("✅ 图像分割示例已保存为 opencv_image_segmentation.png")
    plt.show()
    plt.close()

# 运行图像分割演示
image_segmentation_demo()

# 4. 对象检测和识别
print("\n4. 对象检测和识别")
print("-" * 50)

def object_detection_demo():
    """对象检测演示"""
    
    # 创建包含不同对象的测试图像
    img = np.zeros((400, 600, 3), dtype=np.uint8)
    
    # 绘制各种形状作为"对象"
    # 圆形对象
    cv2.circle(img, (100, 100), 40, (0, 255, 0), -1)
    cv2.circle(img, (150, 200), 35, (0, 255, 0), -1)
    cv2.circle(img, (400, 150), 45, (0, 255, 0), -1)
    
    # 矩形对象
    cv2.rectangle(img, (250, 50), (350, 120), (255, 0, 0), -1)
    cv2.rectangle(img, (450, 200), (550, 280), (255, 0, 0), -1)
    
    # 三角形对象
    triangle1 = np.array([[200, 300], [250, 350], [150, 350]], np.int32)
    cv2.fillPoly(img, [triangle1], (0, 0, 255))
    
    triangle2 = np.array([[500, 300], [550, 350], [450, 350]], np.int32)
    cv2.fillPoly(img, [triangle2], (0, 0, 255))
    
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    fig.suptitle('OpenCV对象检测方法', fontsize=16, fontweight='bold')
    
    # 1. 原图
    axes[0, 0].imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    axes[0, 0].set_title('原始图像')
    axes[0, 0].axis('off')
    
    # 2. 模板匹配
    # 创建圆形模板
    template = np.zeros((80, 80, 3), dtype=np.uint8)
    cv2.circle(template, (40, 40), 35, (0, 255, 0), -1)
    
    # 模板匹配
    gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray_template = cv2.cvtColor(template, cv2.COLOR_BGR2GRAY)
    
    result = cv2.matchTemplate(gray_img, gray_template, cv2.TM_CCOEFF_NORMED)
    threshold = 0.6
    locations = np.where(result >= threshold)
    
    template_match_img = img.copy()
    w, h = gray_template.shape[::-1]
    
    for pt in zip(*locations[::-1]):
        cv2.rectangle(template_match_img, pt, (pt[0] + w, pt[1] + h), (255, 255, 0), 2)
    
    axes[0, 1].imshow(cv2.cvtColor(template_match_img, cv2.COLOR_BGR2RGB))
    axes[0, 1].set_title('模板匹配 (圆形检测)')
    axes[0, 1].axis('off')
    
    # 3. 霍夫圆检测
    hough_circle_img = img.copy()
    circles = cv2.HoughCircles(gray_img, cv2.HOUGH_GRADIENT, 1, 50,
                              param1=50, param2=30, minRadius=20, maxRadius=60)
    
    if circles is not None:
        circles = np.round(circles[0, :]).astype("int")
        for (x, y, r) in circles:
            cv2.circle(hough_circle_img, (x, y), r, (255, 255, 0), 2)
            cv2.circle(hough_circle_img, (x, y), 2, (255, 255, 0), 3)
    
    axes[0, 2].imshow(cv2.cvtColor(hough_circle_img, cv2.COLOR_BGR2RGB))
    axes[0, 2].set_title(f'霍夫圆检测 ({len(circles) if circles is not None else 0}个)')
    axes[0, 2].axis('off')
    
    # 4. 轮廓分析 - 形状识别
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    _, thresh = cv2.threshold(gray, 50, 255, cv2.THRESH_BINARY)
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    shape_detection_img = img.copy()
    
    def detect_shape(contour):
        """根据轮廓检测形状"""
        epsilon = 0.02 * cv2.arcLength(contour, True)
        approx = cv2.approxPolyDP(contour, epsilon, True)
        
        if len(approx) == 3:
            return "Triangle"
        elif len(approx) == 4:
            return "Rectangle"
        else:
            return "Circle"
    
    for contour in contours:
        if cv2.contourArea(contour) > 500:
            shape = detect_shape(contour)
            M = cv2.moments(contour)
            if M["m00"] != 0:
                cx = int(M["m10"] / M["m00"])
                cy = int(M["m01"] / M["m00"])
                
                cv2.drawContours(shape_detection_img, [contour], -1, (255, 255, 0), 2)
                cv2.putText(shape_detection_img, shape, (cx-30, cy), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
    
    axes[1, 0].imshow(cv2.cvtColor(shape_detection_img, cv2.COLOR_BGR2RGB))
    axes[1, 0].set_title('形状识别')
    axes[1, 0].axis('off')
    
    # 5. 颜色检测
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    
    # 定义绿色范围
    lower_green = np.array([40, 50, 50])
    upper_green = np.array([80, 255, 255])
    
    # 创建mask
    green_mask = cv2.inRange(hsv, lower_green, upper_green)
    green_result = cv2.bitwise_and(img, img, mask=green_mask)
    
    axes[1, 1].imshow(cv2.cvtColor(green_result, cv2.COLOR_BGR2RGB))
    axes[1, 1].set_title('颜色检测 (绿色)')
    axes[1, 1].axis('off')
    
    # 6. 边缘检测 + 直线检测
    edges = cv2.Canny(gray, 50, 150, apertureSize=3)
    
    # 霍夫直线检测
    lines = cv2.HoughLinesP(edges, 1, np.pi/180, threshold=50, 
                           minLineLength=50, maxLineGap=10)
    
    line_detection_img = img.copy()
    if lines is not None:
        for line in lines:
            x1, y1, x2, y2 = line[0]
            cv2.line(line_detection_img, (x1, y1), (x2, y2), (255, 255, 0), 2)
    
    axes[1, 2].imshow(cv2.cvtColor(line_detection_img, cv2.COLOR_BGR2RGB))
    axes[1, 2].set_title(f'直线检测 ({len(lines) if lines is not None else 0}条)')
    axes[1, 2].axis('off')
    
    plt.tight_layout()
    plt.savefig('opencv_object_detection.png', dpi=300, bbox_inches='tight')
    print("✅ 对象检测示例已保存为 opencv_object_detection.png")
    plt.show()
    plt.close()

# 运行对象检测演示
object_detection_demo()

# 5. 深度学习集成
print("\n5. OpenCV深度学习集成")
print("-" * 50)

def deep_learning_integration():
    """展示OpenCV与深度学习的集成"""
    
    print("OpenCV深度学习集成特性:")
    
    # DNN模块功能展示
    dnn_features = {
        "DNN模块功能": [
            "加载预训练模型 (TensorFlow, PyTorch, Caffe, ONNX)",
            "图像分类 (ImageNet模型)",
            "对象检测 (YOLO, SSD, R-CNN)",
            "语义分割 (DeepLab, U-Net)",
            "人脸检测和识别",
            "姿态估计",
            "文本检测和识别"
        ],
        
        "支持的框架": [
            "TensorFlow (.pb, .pbtxt)",
            "PyTorch (.pt, .pth)",
            "Caffe (.caffemodel, .prototxt)",
            "ONNX (.onnx)",
            "Darknet (.weights, .cfg)"
        ],
        
        "常用预训练模型": [
            "MobileNet-SSD (对象检测)",
            "YOLOv3/v4/v5 (实时对象检测)",
            "OpenPose (人体姿态估计)",
            "EAST (文本检测)",
            "FaceNet (人脸识别)",
            "ResNet, VGG (图像分类)"
        ]
    }
    
    # 创建展示图
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))
    fig.suptitle('OpenCV深度学习集成示例', fontsize=16, fontweight='bold')
    
    # 1. 模拟深度学习工作流
    workflow_img = np.ones((300, 400, 3), dtype=np.uint8) * 255
    
    # 绘制工作流程图
    # 输入图像
    cv2.rectangle(workflow_img, (20, 20), (120, 80), (200, 200, 255), -1)
    cv2.putText(workflow_img, 'Input', (35, 55), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 2)
    
    # 预处理
    cv2.rectangle(workflow_img, (140, 20), (240, 80), (255, 200, 200), -1)
    cv2.putText(workflow_img, 'Preprocess', (150, 55), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 2)
    
    # DNN推理
    cv2.rectangle(workflow_img, (260, 20), (360, 80), (200, 255, 200), -1)
    cv2.putText(workflow_img, 'DNN', (285, 55), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 2)
    
    # 后处理
    cv2.rectangle(workflow_img, (80, 120), (180, 180), (255, 255, 200), -1)
    cv2.putText(workflow_img, 'Postprocess', (90, 155), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 2)
    
    # 输出结果
    cv2.rectangle(workflow_img, (220, 120), (320, 180), (255, 200, 255), -1)
    cv2.putText(workflow_img, 'Output', (240, 155), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 2)
    
    # 绘制箭头
    cv2.arrowedLine(workflow_img, (120, 50), (140, 50), (0, 0, 0), 2)
    cv2.arrowedLine(workflow_img, (240, 50), (260, 50), (0, 0, 0), 2)
    cv2.arrowedLine(workflow_img, (310, 80), (150, 120), (0, 0, 0), 2)
    cv2.arrowedLine(workflow_img, (180, 150), (220, 150), (0, 0, 0), 2)
    
    axes[0, 0].imshow(cv2.cvtColor(workflow_img, cv2.COLOR_BGR2RGB))
    axes[0, 0].set_title('深度学习工作流')
    axes[0, 0].axis('off')
    
    # 2. 代码示例展示
    code_example = '''
# OpenCV DNN使用示例
import cv2
import numpy as np

# 1. 加载预训练模型
net = cv2.dnn.readNet('model.weights', 'model.cfg')

# 2. 准备输入
blob = cv2.dnn.blobFromImage(image, 
                            scalefactor=1/255.0,
                            size=(416, 416),
                            swapRB=True, 
                            crop=False)

# 3. 设置输入
net.setInput(blob)

# 4. 前向推理
outputs = net.forward()

# 5. 后处理
boxes, confidences, class_ids = [], [], []
for output in outputs:
    for detection in output:
        scores = detection[5:]
        class_id = np.argmax(scores)
        confidence = scores[class_id]
        
        if confidence > 0.5:
            # 提取边界框信息
            center_x = int(detection[0] * width)
            center_y = int(detection[1] * height)
            w = int(detection[2] * width)
            h = int(detection[3] * height)
            
            x = int(center_x - w/2)
            y = int(center_y - h/2)
            
            boxes.append([x, y, w, h])
            confidences.append(float(confidence))
            class_ids.append(class_id)

# 6. 非极大值抑制
indices = cv2.dnn.NMSBoxes(boxes, 
                          confidences, 
                          0.5, 0.4)
    '''
    
    axes[0, 1].text(0.05, 0.95, code_example, transform=axes[0, 1].transAxes,
                   fontsize=8, verticalalignment='top', fontfamily='monospace',
                   bbox=dict(boxstyle="round,pad=0.5", facecolor="lightgray"))
    axes[0, 1].set_title('DNN API使用示例')
    axes[0, 1].axis('off')
    
    # 3. 性能对比
    performance_data = {
        'Framework': ['OpenCV DNN', 'TensorFlow', 'PyTorch', 'ONNX Runtime'],
        'Speed (fps)': [45, 30, 35, 50],
        'Memory (MB)': [120, 800, 600, 200],
        'Model Size': ['Small', 'Large', 'Medium', 'Small']
    }
    
    x = np.arange(len(performance_data['Framework']))
    width = 0.35
    
    axes[1, 0].bar(x - width/2, performance_data['Speed (fps)'], width, 
                  label='速度 (fps)', alpha=0.8, color='skyblue')
    axes[1, 0].set_xlabel('框架')
    axes[1, 0].set_ylabel('性能指标')
    axes[1, 0].set_title('推理性能对比')
    axes[1, 0].set_xticks(x)
    axes[1, 0].set_xticklabels(performance_data['Framework'], rotation=45)
    axes[1, 0].legend()
    axes[1, 0].grid(True, alpha=0.3)
    
    # 4. 应用场景
    applications = [
        "实时对象检测",
        "人脸识别系统", 
        "自动驾驶",
        "医学图像分析",
        "工业质检",
        "安防监控",
        "增强现实",
        "图像搜索"
    ]
    
    y_pos = np.arange(len(applications))
    importance = [90, 85, 95, 80, 88, 92, 75, 70]
    
    bars = axes[1, 1].barh(y_pos, importance, color='lightgreen', alpha=0.8)
    axes[1, 1].set_yticks(y_pos)
    axes[1, 1].set_yticklabels(applications)
    axes[1, 1].set_xlabel('重要性分数')
    axes[1, 1].set_title('OpenCV在AI中的应用')
    axes[1, 1].grid(True, alpha=0.3)
    
    # 添加数值标签
    for i, (bar, score) in enumerate(zip(bars, importance)):
        width = bar.get_width()
        axes[1, 1].text(width + 1, bar.get_y() + bar.get_height()/2, 
                        f'{score}%', ha='left', va='center')
    
    plt.tight_layout()
    plt.savefig('opencv_deep_learning_integration.png', dpi=300, bbox_inches='tight')
    print("✅ 深度学习集成示例已保存为 opencv_deep_learning_integration.png")
    plt.show()
    plt.close()
    
    # 输出详细功能
    for category, features in dnn_features.items():
        print(f"\n{category}:")
        for feature in features:
            print(f"  • {feature}")

# 运行深度学习集成演示
deep_learning_integration()

# 6. 实时视频处理
print("\n6. 实时视频处理概念")
print("-" * 50)

def video_processing_concepts():
    """视频处理概念演示"""
    
    print("OpenCV视频处理功能:")
    
    video_features = {
        "视频读取和写入": [
            "cv2.VideoCapture() - 读取视频文件或摄像头",
            "cv2.VideoWriter() - 写入视频文件",
            "支持多种格式: MP4, AVI, MOV, MKV等",
            "实时摄像头数据获取",
            "网络摄像头和IP摄像头支持"
        ],
        
        "帧处理技术": [
            "帧差法 - 运动检测",
            "背景减除 - MOG2, KNN算法",
            "光流法 - Lucas-Kanade, Farneback",
            "目标跟踪 - KCF, CSRT, MIL等",
            "多目标跟踪 - DeepSORT, ByteTrack"
        ],
        
        "实时应用": [
            "人脸检测和识别",
            "手势识别",
            "运动分析",
            "车辆检测和计数",
            "行为分析",
            "异常检测"
        ]
    }
    
    # 创建视频处理流程图
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))
    fig.suptitle('OpenCV视频处理技术', fontsize=16, fontweight='bold')
    
    # 1. 视频处理流程
    flow_img = np.ones((300, 500, 3), dtype=np.uint8) * 255
    
    # 绘制流程图
    steps = [
        ("视频输入", (60, 50), (120, 100)),
        ("帧提取", (180, 50), (240, 100)),
        ("图像处理", (300, 50), (360, 100)),
        ("特征检测", (420, 50), (480, 100)),
        ("目标跟踪", (120, 150), (180, 200)),
        ("行为分析", (240, 150), (300, 200)),
        ("结果输出", (360, 150), (420, 200))
    ]
    
    colors = [(255, 200, 200), (200, 255, 200), (200, 200, 255), 
              (255, 255, 200), (255, 200, 255), (200, 255, 255), (220, 220, 220)]
    
    for i, (text, pt1, pt2) in enumerate(steps):
        cv2.rectangle(flow_img, pt1, pt2, colors[i % len(colors)], -1)
        cv2.rectangle(flow_img, pt1, pt2, (0, 0, 0), 2)
        
        # 计算文本位置
        text_size = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, 0.4, 1)[0]
        text_x = pt1[0] + (pt2[0] - pt1[0] - text_size[0]) // 2
        text_y = pt1[1] + (pt2[1] - pt1[1] + text_size[1]) // 2
        
        cv2.putText(flow_img, text, (text_x, text_y), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 0, 0), 1)
    
    # 绘制箭头
    arrows = [
        ((140, 75), (160, 75)),
        ((260, 75), (280, 75)),
        ((380, 75), (400, 75)),
        ((450, 100), (150, 150)),
        ((200, 175), (220, 175)),
        ((320, 175), (340, 175))
    ]
    
    for start, end in arrows:
        cv2.arrowedLine(flow_img, start, end, (0, 0, 0), 2)
    
    axes[0, 0].imshow(cv2.cvtColor(flow_img, cv2.COLOR_BGR2RGB))
    axes[0, 0].set_title('视频处理流程')
    axes[0, 0].axis('off')
    
    # 2. 背景减除示例（模拟）
    # 创建模拟的背景和前景
    background = np.ones((200, 300, 3), dtype=np.uint8) * 100
    
    # 添加静态背景元素
    cv2.rectangle(background, (50, 50), (100, 150), (150, 150, 150), -1)
    cv2.circle(background, (200, 100), 30, (120, 120, 120), -1)
    
    # 创建带有运动对象的帧
    current_frame = background.copy()
    cv2.circle(current_frame, (150, 100), 20, (0, 0, 255), -1)  # 运动对象
    
    # 模拟背景减除结果
    diff = cv2.absdiff(background, current_frame)
    gray_diff = cv2.cvtColor(diff, cv2.COLOR_BGR2GRAY)
    _, motion_mask = cv2.threshold(gray_diff, 30, 255, cv2.THRESH_BINARY)
    
    # 创建显示图像
    display_img = np.hstack([
        cv2.cvtColor(background, cv2.COLOR_BGR2RGB),
        cv2.cvtColor(current_frame, cv2.COLOR_BGR2RGB),
        cv2.cvtColor(cv2.cvtColor(motion_mask, cv2.COLOR_GRAY2BGR), cv2.COLOR_BGR2RGB)
    ])
    
    axes[0, 1].imshow(display_img)
    axes[0, 1].set_title('背景减除: 背景 | 当前帧 | 运动检测')
    axes[0, 1].axis('off')
    
    # 3. 目标跟踪算法比较
    tracking_algorithms = {
        'KCF': {'速度': 85, '准确性': 75, '鲁棒性': 70},
        'CSRT': {'速度': 60, '准确性': 90, '鲁棒性': 85},
        'MIL': {'速度': 70, '准确性': 65, '鲁棒性': 60},
        'TLD': {'速度': 50, '准确性': 80, '鲁棒性': 75},
        'MOSSE': {'速度': 95, '准确性': 60, '鲁棒性': 55}
    }
    
    algorithms = list(tracking_algorithms.keys())
    metrics = ['速度', '准确性', '鲁棒性']
    
    x = np.arange(len(algorithms))
    width = 0.25
    
    for i, metric in enumerate(metrics):
        values = [tracking_algorithms[alg][metric] for alg in algorithms]
        axes[1, 0].bar(x + i*width, values, width, label=metric, alpha=0.8)
    
    axes[1, 0].set_xlabel('跟踪算法')
    axes[1, 0].set_ylabel('性能分数')
    axes[1, 0].set_title('目标跟踪算法性能对比')
    axes[1, 0].set_xticks(x + width)
    axes[1, 0].set_xticklabels(algorithms)
    axes[1, 0].legend()
    axes[1, 0].grid(True, alpha=0.3)
    
    # 4. 实际应用案例
    applications = [
        "交通监控\n车辆计数",
        "安防系统\n入侵检测", 
        "体育分析\n运动跟踪",
        "医疗监护\n患者监控",
        "工业检测\n产品质量",
        "零售分析\n客流统计"
    ]
    
    # 创建应用展示
    app_img = np.ones((300, 400, 3), dtype=np.uint8) * 240
    
    positions = [(80, 60), (320, 60), (80, 160), (320, 160), (80, 260), (320, 260)]
    
    for i, (app, pos) in enumerate(zip(applications, positions)):
        # 绘制应用图标
        color = [(255, 200, 200), (200, 255, 200), (200, 200, 255),
                (255, 255, 200), (255, 200, 255), (200, 255, 255)][i]
        
        cv2.circle(app_img, pos, 25, color, -1)
        cv2.circle(app_img, pos, 25, (0, 0, 0), 2)
        
        # 添加应用名称
        lines = app.split('\n')
        for j, line in enumerate(lines):
            text_size = cv2.getTextSize(line, cv2.FONT_HERSHEY_SIMPLEX, 0.3, 1)[0]
            text_x = pos[0] - text_size[0] // 2
            text_y = pos[1] + 40 + j * 15
            cv2.putText(app_img, line, (text_x, text_y), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.3, (0, 0, 0), 1)
    
    axes[1, 1].imshow(cv2.cvtColor(app_img, cv2.COLOR_BGR2RGB))
    axes[1, 1].set_title('OpenCV视频处理应用场景')
    axes[1, 1].axis('off')
    
    plt.tight_layout()
    plt.savefig('opencv_video_processing.png', dpi=300, bbox_inches='tight')
    print("✅ 视频处理概念已保存为 opencv_video_processing.png")
    plt.show()
    plt.close()
    
    # 输出详细功能
    for category, features in video_features.items():
        print(f"\n{category}:")
        for feature in features:
            print(f"  • {feature}")

# 运行视频处理概念演示
video_processing_concepts()

# 7. 清理临时文件和总结
print("\n7. 清理临时文件和总结")
print("-" * 50)

import os
temp_files = [
    'opencv_basic_operations.png',
    'opencv_feature_detection.png',
    'opencv_image_segmentation.png',
    'opencv_object_detection.png',
    'opencv_deep_learning_integration.png',
    'opencv_video_processing.png'
]

print("清理生成的图片文件...")
for file in temp_files:
    try:
        if os.path.exists(file):
            os.remove(file)
            print(f"  已删除: {file}")
    except Exception as e:
        print(f"  删除失败 {file}: {e}")

# 8. OpenCV学习路径和最佳实践
print("\n8. OpenCV学习路径和最佳实践")
print("-" * 50)

learning_path = [
    "🔰 基础阶段",
    "  • 图像读取、显示、保存",
    "  • 基本图像操作（缩放、旋转、裁剪）",
    "  • 颜色空间转换",
    "  • 基础图像滤波",
    "",
    "🎯 进阶阶段", 
    "  • 特征检测和描述",
    "  • 图像分割技术",
    "  • 轮廓分析和形状识别",
    "  • 模板匹配和对象检测",
    "",
    "🚀 高级阶段",
    "  • 立体视觉和深度估计",
    "  • 机器学习集成",
    "  • 深度学习DNN模块",
    "  • 实时视频处理",
    "",
    "🏆 专家阶段",
    "  • 自定义算法开发",
    "  • 性能优化技术",
    "  • 跨平台部署",
    "  • 工业级应用开发"
]

best_practices = [
    "📊 性能优化",
    "  • 合理选择数据类型（uint8 vs float32）",
    "  • 使用向量化操作避免循环",
    "  • 利用多线程和GPU加速",
    "  • 内存管理和资源释放",
    "",
    "🔧 代码质量",
    "  • 错误处理和边界检查",
    "  • 参数验证和类型检查", 
    "  • 模块化设计和代码复用",
    "  • 文档注释和单元测试",
    "",
    "🎨 图像处理技巧",
    "  • 预处理和后处理流程",
    "  • 多尺度处理提高鲁棒性",
    "  • 噪声处理和图像增强",
    "  • 结果可视化和调试",
    "",
    "🌐 工程应用",
    "  • 实时性能监控和优化",
    "  • 跨平台兼容性考虑",
    "  • 配置管理和参数调优",
    "  • 日志记录和错误追踪"
]

application_domains = [
    "🏥 医疗影像: X光、CT、MRI图像分析",
    "🚗 自动驾驶: 车道检测、目标识别、深度估计",
    "🏭 工业检测: 缺陷检测、质量控制、机器视觉",
    "🔒 安防监控: 人脸识别、行为分析、异常检测",
    "📱 移动应用: AR/VR、实时滤镜、扫码识别",
    "🎮 游戏娱乐: 手势控制、表情捕捉、动作识别",
    "🌾 农业科技: 作物监测、病虫害检测、产量预测",
    "🛰️ 遥感图像: 地理信息、环境监测、灾害评估"
]

print("OpenCV学习路径:")
for item in learning_path:
    print(item)

print(f"\nOpenCV开发最佳实践:")
for item in best_practices:
    print(item)

print(f"\nOpenCV主要应用领域:")
for domain in application_domains:
    print(f"  {domain}")

print("\n" + "="*70)
print("OpenCV计算机视觉教程完成！")
print("="*70)

print("\n🎯 关键要点:")
print("  - OpenCV是计算机视觉和图像处理的核心库")
print("  - 掌握基础图像操作是计算机视觉的基础")
print("  - 特征检测和对象识别是核心技能")
print("  - 深度学习集成让OpenCV更加强大")
print("  - 实时视频处理在现实应用中至关重要")
print("  - 性能优化对于实际部署非常重要")
print("  - OpenCV在AI和计算机视觉领域应用广泛")
