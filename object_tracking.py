import cv2

# gets feed from camera
feed = cv2.VideoCapture(0)

# openCV tracker function
tracker = cv2.TrackerCSRT_create()

# captures a frame and resizes it
frame = feed.read()[1]
frame = cv2.resize(frame, (640,440)) 

# opens a window to select the object you want to track
bbox = cv2.selectROI("Select Object", frame,False)

tracker.init(frame,bbox)

# creates rectangle around selected area
def createTrackingBox(frame,bbox):
    x, y, w, h = int(bbox[0]), int(bbox[1]),int(bbox[2]),int(bbox[3])
    cv2.rectangle(frame, (x,y), ((x+w),(y+h)),(0,0,255),3,1)


# keeps camera window open until user press "q"
while feed.isOpened():
    # closes the select window after selection
    cv2.destroyWindow("Select Object")
    
    # captures a frame from feed & resizes
    frame = feed.read()[1]
    frame = cv2.resize(frame, (640,440))

    # updates tracked object as it moves
    bbox = tracker.update(frame)[1]

    # creates box around the object that is being tracked
    createTrackingBox(frame,bbox)

    # displays camera feed via window
    cv2.imshow("Camera Feeds", frame)

    # quits when sure presses the "q" key
    key = cv2.waitKey(1)
    if key == 113:
        break


feed.release()
cv2.destoryAllWindows()
