import { useEffect, useState } from 'react';

export default function BackendSessions() {
  const [sessions, setSessions] = useState(null);
  const [error, setError] = useState(null);

  useEffect(() => {
    const controller = new AbortController();

    async function loadSessions() {
      try {
        const response = await fetch('/api/sessions', {
          headers: { Accept: 'application/json' },
          signal: controller.signal,
        });

        if (!response.ok) {
          throw new Error(`Django returned HTTP ${response.status}`);
        }

        const data = await response.json();
        setSessions(data);
      } catch (error) {
        if (error.name !== 'AbortError') {
          setError(error.message);
        }
      }
    }

    loadSessions();

    return () => controller.abort();
  }, []);

  return (
    <section>
      <h2>Sessions from Django</h2>
      {error && <p>{error}</p>}
      {!error && sessions === null && <p>Loading sessions…</p>}
      {sessions?.length === 0 && <p>No sessions yet.</p>}
      <ul>
        {sessions?.map((session) => (
          <li key={session.id}>
            {session.date} · {session.duration} min · {session.notes}
          </li>
        ))}
      </ul>
    </section>
  );
}
