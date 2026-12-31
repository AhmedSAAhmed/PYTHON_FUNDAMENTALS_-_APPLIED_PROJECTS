import { Component, type ReactNode } from "react";

/** Try a download again before giving up. Short drops are common on mobile networks. */
export async function retry<T>(load: () => Promise<T>, tries = 4): Promise<T> {
  for (let i = 1; ; i++) {
    try {
      return await load();
    } catch (error) {
      if (i >= tries) throw error;
      await new Promise((r) => setTimeout(r, 400 * i));
    }
  }
}
export function ReloadMessage() {
  return (
    <div role="alert" className="reload">
      <h2>This page did not load completely</h2>
      <p>
        The connection was probably interrupted. Your progress is saved in this
        browser.
      </p>
      <button className="primary" onClick={() => location.reload()}>
        Reload the page
      </button>
    </div>
  );
}
/** Show a way to continue when part of the page cannot be loaded or drawn. */
export class Recover extends Component<
  { children: ReactNode },
  { failed: boolean }
> {
  state = { failed: false };
  static getDerivedStateFromError() {
    return { failed: true };
  }
  render() {
    return this.state.failed ? <ReloadMessage /> : this.props.children;
  }
}
