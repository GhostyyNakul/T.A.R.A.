import { useState, useEffect, useRef } from "react";
import "./Output.css";

function Output() {
  const [logs, setLogs] = useState([]);
  const outputRef = useRef(null);

  useEffect(() => {
    window.addLog = (message) => {
      setLogs((previous) => [...previous, message]);
    };

    return () => {
      delete window.addLog;
    };
  }, []);

  useEffect(() => {
    if (outputRef.current) {
      outputRef.current.scrollTop =
        outputRef.current.scrollHeight;
    }
  }, [logs]);

  return (
    <div className="output-container">
      <div className="output-header">LIVE OUTPUT</div>

      <div className="output-content" ref={outputRef}>
        {logs.map((log, index) => (
          <p
            key={index}
            className={log.startsWith("TARA:") ? "tara-response" : ""}
          >
            {log}
          </p>
        ))}
      </div>
    </div>
  );
}

export default Output;