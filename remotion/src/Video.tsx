import { AbsoluteFill, Img, Sequence, staticFile } from "remotion";

export default function Video() {
  return (
    <AbsoluteFill style={{ backgroundColor: 'black' }}>
      <Sequence from={0} durationInFrames={90}>
        <AbsoluteFill>
          <Img src={staticFile("_ASL9923.jpg")}
            style={{
              width: "100%",
              height: "100%",
              objectFit: "cover",
            }}
          />

          <div
            style={{
              position: "absolute",
              bottom: 80,
              left: 0,
              right: 0,
              textAlign: "center",
              fontSize: 58,
              fontWeight: "bold",
              color: "white",
              textShadow: "0 0 20px black",
            }}
          >
            Scene 1
          </div>
        </AbsoluteFill>
      </Sequence>
      <Sequence from={90} durationInFrames={90}>
        <AbsoluteFill>
          <Img src={staticFile("_ASL9969.jpg")}
            style={{
              width: "100%",
              height: "100%",
              objectFit: "cover",
            }}
          />

          <div
            style={{
              position: "absolute",
              bottom: 80,
              left: 0,
              right: 0,
              textAlign: "center",
              fontSize: 58,
              fontWeight: "bold",
              color: "white",
              textShadow: "0 0 20px black",
            }}
          >
            Scene 2
          </div>
        </AbsoluteFill>
      </Sequence>
      <Sequence from={180} durationInFrames={90}>
        <AbsoluteFill>
          <Img src={staticFile("_ASL9971.jpg")}
            style={{
              width: "100%",
              height: "100%",
              objectFit: "cover",
            }}
          />

          <div
            style={{
              position: "absolute",
              bottom: 80,
              left: 0,
              right: 0,
              textAlign: "center",
              fontSize: 58,
              fontWeight: "bold",
              color: "white",
              textShadow: "0 0 20px black",
            }}
          >
            Scene 3
          </div>
        </AbsoluteFill>
      </Sequence>
      <Sequence from={270} durationInFrames={90}>
        <AbsoluteFill>
          <Img src={staticFile("_ASL9976.jpg")}
            style={{
              width: "100%",
              height: "100%",
              objectFit: "cover",
            }}
          />

          <div
            style={{
              position: "absolute",
              bottom: 80,
              left: 0,
              right: 0,
              textAlign: "center",
              fontSize: 58,
              fontWeight: "bold",
              color: "white",
              textShadow: "0 0 20px black",
            }}
          >
            Scene 4
          </div>
        </AbsoluteFill>
      </Sequence>
      <Sequence from={360} durationInFrames={90}>
        <AbsoluteFill>
          <Img src={staticFile("_ASL9984.jpg")}
            style={{
              width: "100%",
              height: "100%",
              objectFit: "cover",
            }}
          />

          <div
            style={{
              position: "absolute",
              bottom: 80,
              left: 0,
              right: 0,
              textAlign: "center",
              fontSize: 58,
              fontWeight: "bold",
              color: "white",
              textShadow: "0 0 20px black",
            }}
          >
            Scene 5
          </div>
        </AbsoluteFill>
      </Sequence>
    </AbsoluteFill>
  );
}