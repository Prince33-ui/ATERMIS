function BrandMark({ size = 30, stroke = '#FAFAF7' }) {
  return (
    <span
      className="brand-mark"
      style={{ width: size, height: size }}
    >
      <svg viewBox="0 0 24 24" fill="none" width={size * 0.53} height={size * 0.53}>
        <path
          d="M12 21s-7-4.5-7-10.5A4.5 4.5 0 0 1 12 6a4.5 4.5 0 0 1 7 4.5C19 16.5 12 21 12 21z"
          stroke={stroke}
          strokeWidth="1.6"
          fill="none"
        />
        <path
          d="M9 11h2l1-2 1.5 4 1-2h1.5"
          stroke={stroke}
          strokeWidth="1.4"
          strokeLinecap="round"
          strokeLinejoin="round"
        />
      </svg>
    </span>
  );
}

export default BrandMark;
