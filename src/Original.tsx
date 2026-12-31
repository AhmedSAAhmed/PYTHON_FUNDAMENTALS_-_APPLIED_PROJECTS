import sources from "../sources.json";

/** Links to the source book's own notebooks. They stay on the author's pages. */
export function Original({ chapter }: { chapter: number }) {
  const page = sources[chapter],
    [worked, blank] = page.links || [];
  if (!worked && !blank) return null;
  return (
    <div className="original">
      <h4>Additional info</h4>
      <p>
        Original notebook for chapter {chapter} by Allen B. Downey, from Think
        Python, 3rd edition. It opens in Google Colab.
      </p>
      <div className="flex">
        {worked && <a href={worked}>Open the original notebook</a>}
        {blank && <a href={blank}>Open the original without solutions</a>}
        <a href={page.url}>Read the original chapter</a>
      </div>
    </div>
  );
}
