import Link from "next/link";
import type { ReactNode } from "react";

type Variant = "gold" | "outline" | "ghost";
type Size = "sm" | "md" | "lg";

interface ButtonProps {
  children: ReactNode;
  variant?: Variant;
  size?: Size;
  href?: string;
  onClick?: () => void;
  className?: string;
  type?: "button" | "submit" | "reset";
  disabled?: boolean;
  external?: boolean;
  "aria-label"?: string;
}

const variantClasses: Record<Variant, string> = {
  gold: "bg-[#9b3a5c] text-white hover:bg-[#7a2d49] shadow-sm hover:shadow-md",
  outline:
    "border border-[#9b3a5c] text-[#9b3a5c] hover:bg-[#9b3a5c] hover:text-white",
  ghost:
    "text-[#9b3a5c] hover:text-[#7a2d49] underline-offset-4 hover:underline",
};

const sizeClasses: Record<Size, string> = {
  sm: "px-5 py-2 text-xs tracking-[0.15em]",
  md: "px-7 py-3 text-xs tracking-[0.2em]",
  lg: "px-10 py-4 text-sm tracking-[0.2em]",
};

export function Button({
  children,
  variant = "gold",
  size = "md",
  href,
  onClick,
  className = "",
  type = "button",
  disabled = false,
  external = false,
  "aria-label": ariaLabel,
}: ButtonProps) {
  const base =
    "inline-flex items-center justify-center gap-2 font-[family-name:var(--font-montserrat)] uppercase rounded-full transition-all duration-200 cursor-pointer";
  const classes = `${base} ${variantClasses[variant]} ${sizeClasses[size]} ${disabled ? "opacity-50 pointer-events-none" : ""} ${className}`;

  if (href) {
    if (external) {
      return (
        <a
          href={href}
          target="_blank"
          rel="noopener noreferrer"
          className={classes}
          aria-label={ariaLabel}
        >
          {children}
        </a>
      );
    }
    return (
      <Link href={href} className={classes} aria-label={ariaLabel}>
        {children}
      </Link>
    );
  }

  return (
    <button
      type={type}
      onClick={onClick}
      className={classes}
      disabled={disabled}
      aria-label={ariaLabel}
    >
      {children}
    </button>
  );
}
