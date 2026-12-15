import React from 'react';

/**
 * Character-by-character vertical roll hover animation.
 */
export default function RollingText({ text }) {
  const chars = Array.from(String(text || ''));
  return (
    <span className="rolling-link-text" aria-label={text}>
      {chars.map((char, idx) => {
        const displayChar = char === ' ' ? '\u00A0' : char;
        return (
          <span
            key={`${char}-${idx}`}
            className="rolling-char-slot"
            style={{ '--char-index': idx }}
            aria-hidden="true"
          >
            <span className="rolling-char-primary">{displayChar}</span>
            <span className="rolling-char-clone">{displayChar}</span>
          </span>
        );
      })}
    </span>
  );
}
