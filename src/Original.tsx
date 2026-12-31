import sources from "../sources.json";

/** Recommended further study. The links open the author's own pages. */
export function Original({ chapter }: { chapter: number }) {
  const page = sources[chapter],
    [worked, blank] = page.links || [];
  if (!worked && !blank) return null;
  return (
    <div className="original">
      <h4>
        Additional info &amp; exercises from <cite>Think Python</cite>, 3rd
        edition
      </h4>
      <p>
        Want to go deeper? We recommend chapter {chapter} of this book by Allen
        B. Downey. It looks at the same ideas from another angle, with more
        examples and exercises to try after this lesson.
      </p>
      <div className="flex">
        {worked && <a href={worked}>More examples and exercises</a>}
        {blank && <a href={blank}>Practice version to fill in</a>}
        <a href={page.url}>Read the chapter online</a>
      </div>
    </div>
  );
}
