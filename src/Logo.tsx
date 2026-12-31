import { useId } from "react";

/** The Ahmed Salama mark, with the shapes and colours of the main site. */
export function Logo() {
  const id = useId();
  return (
    <svg
      className="logo"
      viewBox="3 2 32 20"
      fill="none"
      aria-hidden="true"
      focusable="false"
    >
      <defs>
        <linearGradient id={id} x1="0" y1="1" x2="1" y2="0">
          <stop offset="0" stopColor="#68cbfb" />
          <stop offset="0.52" stopColor="#003673" />
          <stop offset="1" stopColor="#03060a" />
        </linearGradient>
      </defs>
      <path d="M4 21L11 3H15.5L8.5 21H4Z" fill={`url(#${id})`} />
      <path d="M13.5 21L20.5 3H25L18 21H13.5Z" fill="#68cbfb" />
      <path
        d="M23 21L30 3H33.5L26.5 21H23Z"
        fill="currentColor"
        fillOpacity="0.65"
      />
    </svg>
  );
}
