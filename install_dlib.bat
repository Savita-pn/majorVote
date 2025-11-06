@echo off
echo Installing dlib and face_recognition properly...
echo.

echo Step 1: Uninstalling existing packages...
pip uninstall -y face_recognition dlib

echo.
echo Step 2: Installing CMake (required for dlib)...
pip install --upgrade cmake

echo.
echo Step 3: Installing dlib with pre-compiled wheel...
pip install dlib --no-cache-dir

echo.
echo Step 4: Installing face_recognition...
pip install face_recognition

echo.
echo Step 5: Testing installation...
python -c "import dlib; import face_recognition; print('SUCCESS: All packages installed correctly')"

echo.
echo Installation complete!
pause