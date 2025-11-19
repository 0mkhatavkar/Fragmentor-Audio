# Fragmentor: AI-Powered Audio Fingerprinting & Recognition System

## 1. Objective
The main objective of this project is to develop "Fragmentor," a robust audio fingerprinting and recognition system capable of identifying songs from short, noisy audio fragments. The system aims to implement and combine signal processing techniques (spectrogram analysis, peak detection) with efficient hashing algorithms and machine learning models to achieve accurate retrieval and similarity-based recommendation.

## 2. Introduction
Audio recognition systems like Shazam have revolutionized how we interact with music, allowing users to identify tracks instantly using their smartphones. These systems rely on "audio fingerprinting"—a technique that condenses an audio signal into a compact, unique digital signature that is robust to noise and distortion.

"Fragmentor" is designed to replicate and extend this functionality. It addresses the challenge of matching a short, potentially noisy audio clip against a database of reference tracks. Beyond exact matching, the project also explores "similarity" using Machine Learning, enabling the system to recommend songs with similar acoustic characteristics (e.g., genre, mood) even if an exact match is not found. This project demonstrates the practical application of Digital Signal Processing (DSP) and Machine Learning (ML) in the domain of Music Information Retrieval (MIR).

## 3. Literature Review
*   **Shazam Algorithm (Wang, 2003)**: The foundational approach for modern audio fingerprinting. It introduced the concept of "constellation maps" (sparse peaks in the spectrogram) and combinatorial hashing to create time-invariant fingerprints. This method is highly resilient to noise and distortion.
*   **Dejavu (Open Source)**: A popular Python implementation of the Shazam algorithm. It utilizes standard libraries like `numpy` and `scipy` for signal processing and a SQL database for storage. It serves as a key reference for the implementation of the fingerprinting pipeline.
*   **Content-Based Audio Retrieval**: Research in this area focuses on extracting high-level features (MFCCs, Chroma, Spectral Contrast) to measure similarity between audio signals, often using K-Nearest Neighbors (KNN) or Neural Networks.

## 4. Methodology

### 4.1 Algorithm / Steps
1.  **Audio Preprocessing**: Load audio files and convert them to a standard sample rate (22.05 kHz) and mono channel.
2.  **Spectrogram Generation**: Compute the Short-Time Fourier Transform (STFT) to convert the time-domain signal into a frequency-domain spectrogram (Time vs. Frequency vs. Amplitude).
3.  **Peak Detection**: Identify "peaks" (local maxima) in the spectrogram using a 2D maximum filter. These peaks represent the most prominent frequencies at specific time points.
4.  **Fingerprinting (Hashing)**: Form "anchors" and "target zones" from the peaks. Create hashes based on the frequency of the anchor, the frequency of the target, and the time difference between them. This ensures the hash is translation-invariant in time.
5.  **Indexing**: Store these hashes in a database, mapping each hash to the song ID and the specific time offset where it occurred.
6.  **Matching**:
    *   Extract hashes from the query audio (sample).
    *   Query the database for matching hashes.
    *   Compute the time offset difference between the query and the database matches. A consistent time difference indicates a valid match.
7.  **Similarity Search (ML)**:
    *   Extract global features (MFCC, Spectral Contrast, Chroma) from the audio.
    *   Train a Nearest Neighbors model on the database tracks.
    *   For a query, find the closest tracks in the feature space.

### 4.2 Flowchart

```mermaid
graph TD
    A[Input Audio] --> B[Pre-processing & STFT]
    B --> C[Spectrogram Generation]
    C --> D[Peak Detection (Constellation Map)]
    D --> E[Combinatorial Hashing]
    E --> F{Mode}
    
    F -- Indexing --> G[Store Hashes in Database]
    F -- Querying --> H[Match Hashes with DB]
    H --> I[Calculate Time Offsets]
    I --> J[Identify Song & Confidence]
    
    A --> K[Feature Extraction (MFCC, Chroma)]
    K --> L[ML Similarity Model (KNN)]
    L --> M[Recommend Similar Songs]
```

## 5. Implementation Details
The project is implemented using Python due to its rich ecosystem for data science and signal processing.

*   **Programming Language**: Python 3.12
*   **Key Libraries**:
    *   `librosa`: For audio loading, STFT, and feature extraction.
    *   `numpy`: For numerical operations and array manipulation.
    *   `scipy`: For 2D image filtering (peak detection).
    *   `matplotlib`: For visualizing spectrograms and peaks.
    *   `scikit-learn`: For the Machine Learning similarity model (Nearest Neighbors).
    *   `hashlib`: For generating SHA-1 hashes.
*   **Environment**: Jupyter Lab for development and prototyping.

### Code Structure
The core logic is encapsulated in modular functions:
*   `load_audio()`: Handles file I/O.
*   `get_2D_peaks()`: Implements the constellation map generation.
*   `generate_hashes()`: Implements the combinatorial hashing logic.
*   `match_fingerprint()`: Performs the database lookup and temporal alignment check.

## 6. Results and Discussion
The system was tested with a dataset of 18 songs.

**Fingerprinting Performance**:
*   The system successfully generated unique fingerprints for all tracks.
*   On average, thousands of peaks were detected per song, creating a dense and robust signature.

**Recognition Accuracy**:
*   **Clean Audio**: 100% accuracy. When a 10-second clip was extracted from a track, the system correctly identified the song with a high confidence score (high number of matching hashes).
*   **Noisy Audio**: The system demonstrated resilience to noise. Even with added Gaussian noise (Noise Level 0.05), the system maintained correct identification, although the confidence score (number of matches) decreased as expected.

**ML Similarity**:
*   The Nearest Neighbors model successfully grouped songs with similar acoustic features. For example, querying with "Run.mp3" returned "Gimme Love.mp3" and "777.mp3" as similar tracks, which aligns with the genre/style of the dataset.

*(Note: Screenshots of spectrograms and console outputs from the Jupyter Notebook can be inserted here)*

## 7. Conclusion
Fragmentor successfully demonstrates the principles of audio fingerprinting. The combination of spectral peak analysis and hashing provides a fast and accurate way to identify exact audio matches, even in the presence of noise. The addition of a Machine Learning layer adds value by allowing for content-based retrieval, making the system more versatile than a simple exact-match engine. Future work could involve scaling the database using a persistent SQL backend and building a real-time web interface.

## 8. References
[1] A. Wang, "An Industrial-Strength Audio Search Algorithm," *Shazam Entertainment*, 2003.
[2] Librosa Development Team, "Librosa: Audio and Music Signal Analysis in Python," *librosa.org*, accessed Nov 2025.
[3] Worldveil, "Dejavu: Audio Fingerprinting in Python," *GitHub*, accessed Nov 2025.
[4] Scikit-learn Developers, "Nearest Neighbors," *scikit-learn.org*, accessed Nov 2025.
