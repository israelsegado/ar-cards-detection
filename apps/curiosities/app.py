import numpy as np
import cv2 as cv
#import cvzone
from time import perf_counter
from apps.shared.detection.camera import Camera 
from apps.shared.utils.paths import SAMPLE_PHOTOS_DIR

colores = {
    "azul": {       
        "rangos": [ ([110, 50, 50], [130, 255, 255]) ],
        "color": (255, 0, 0),
        "src_img": SAMPLE_PHOTOS_DIR / "gold.jpeg"
    },
    "rojo": {
        "rangos": [ ([0, 100, 100], [10, 255, 255]),
                    ([170, 100, 100], [179, 255, 255]) ],
        "color": (0, 0, 255),
        "src_img": SAMPLE_PHOTOS_DIR / "silver.png"
    },
}

def build_mask(imageHSV, color):
    mask = np.zeros(shape=imageHSV.shape[:2], dtype="uint8")

    for rango in color["rangos"]:
        low_range = np.array(rango[0])
        hi_range = np.array(rango[1])

        parcial = cv.inRange(src=imageHSV, lowerb=low_range, upperb=hi_range)

        #tanto la forma como el tipo tiene que ser igual, (480, 640) dtype=uint8
        # print(mask.shape, mask.dtype)
        # print(parcial.shape, parcial.dtype)

        mask = cv.bitwise_or(parcial, mask)
    return mask

def detection(mask, min_area = 20000):
    contour, _ = cv.findContours(image=mask, mode=cv.RETR_EXTERNAL, method=cv.CHAIN_APPROX_SIMPLE)
    if not contour:
        return None

    cnt = max(contour, key=cv.contourArea)
    area = cv.contourArea(cnt)

    if area < min_area:
        return None

    perimeter = cv.arcLength(cnt, closed=True)
    epsilon= 0.01 * perimeter
    approx = cv.approxPolyDP(cnt, epsilon, True)

    rect = cv.minAreaRect(approx)
    box = cv.boxPoints(rect)
    box = np.int32(box)
        
    return {
        "area": area,
        "perimetro": perimeter,
        "vertices": len(approx),
        "caja": box,
        "contorno": cnt,
    }



def read_image(img_src):
    reading = cv.imread(str(img_src))

    if reading is None:
        raise SystemExit("No se pudo leer la imagen: revisa la ruta")

    alto_orig, ancho_orig = reading.shape[:2]

    ancho_nuevo = ancho_orig // 4
    escala = ancho_nuevo / ancho_orig
    alto_nuevo = int(alto_orig * escala)

    image_resize = cv.resize(
        reading,
        (ancho_nuevo, alto_nuevo),
        interpolation=cv.INTER_AREA
    )

    return image_resize



def main():
    inicios = {}
    activo = None
    confirm_secs = no_shapes_secs = 1
    ultima_vez_activo = 0
    with Camera() as camera:
        while True:
            frame = camera.read()
            if frame is None:
                break
            imgHSV = cv.cvtColor(frame, cv.COLOR_BGR2HSV)

            detecciones = {} 
            for nombre, color in colores.items():
                mask = build_mask(imgHSV, color)
                d = detection(mask)
                if d is not None:
                    detecciones[nombre] = d
                    cv.drawContours(image=frame, contours=[d["caja"]], contourIdx=-1, thickness=3, color=colores[nombre]["color"])

            confirmados = {}
            detected = perf_counter()
            for nombre, dicc in detecciones.items():
                if nombre not in inicios:
                    inicios[nombre] = detected

                transcurrido = detected - inicios[nombre]
                #print(len(detecciones))

                if transcurrido > confirm_secs:
                    confirmados[nombre] = dicc["area"]

            if confirmados:
                activo = max(confirmados, key=confirmados.get)

                print(activo)

            for nombre in list(inicios):
                if nombre not in detecciones:
                    del inicios[nombre]

            if activo is not None:
                if activo in detecciones:
                    ultima_vez_activo = detected
                    img_ej_res = read_image(colores[activo]["src_img"])

                elif detected - ultima_vez_activo > no_shapes_secs:
                    activo = None

                if activo is not None:
                    margen = 20

                    alto_frame, ancho_frame = frame.shape[:2]
                    alto_orig, ancho_orig = img_ej_res.shape[:2]

                    # Calculamos el factor de escala para que quepa en el frame
                    escala = min(
                        (ancho_frame - 2 * margen) / ancho_orig,
                        (alto_frame - 2 * margen) / alto_orig
                    )

                    ancho_nuevo = int(ancho_orig * escala)
                    alto_nuevo = int(alto_orig * escala)

                    img_ej_res = cv.resize(
                        img_ej_res,
                        (ancho_nuevo, alto_nuevo),
                        interpolation=cv.INTER_AREA
                    )

                    y1, x1 = margen, margen
                    y2, x2 = y1 + alto_nuevo, x1 + ancho_nuevo

                    frame[y1:y2, x1:x2] = img_ej_res

            #print(inicios)


            cv.imshow("imagen", frame)

            if cv.waitKey(1) & 0xFF == ord('q'):
                break

        camera.release()
        cv.destroyAllWindows()