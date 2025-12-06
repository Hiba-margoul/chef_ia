import ReactMarkdown from "react-markdown";
import { BookOpen, Clock, Users } from "lucide-react";

interface RecipeCardProps {
  content: string;
}

const RecipeCard = ({ content }: RecipeCardProps) => {
  return (
    <div className="max-w-2xl animate-fade-in">
      <div className="bg-card rounded-2xl shadow-card border border-border/50 overflow-hidden">
        {/* Decorative header */}
        <div className="bg-gradient-to-r from-primary/10 via-accent/10 to-mint/10 px-6 py-4 border-b border-border/30">
          <div className="flex items-center gap-2 text-primary">
            <BookOpen className="w-5 h-5" />
            <span className="font-serif font-medium">Recette du Chef</span>
          </div>
        </div>
        
        {/* Recipe content */}
        <div className="p-6 recipe-markdown">
          <ReactMarkdown
            components={{
              h1: ({ children }) => (
                <h1 className="text-2xl font-serif font-bold text-primary mb-3 pb-2 border-b-2 border-accent">
                  {children}
                </h1>
              ),
              h2: ({ children }) => (
                <h2 className="text-xl font-serif font-semibold text-primary mt-6 mb-3 flex items-center gap-2">
                  <span className="text-accent text-sm">◆</span>
                  {children}
                </h2>
              ),
              h3: ({ children }) => (
                <h3 className="text-lg font-serif font-medium text-primary/90 mt-4 mb-2">
                  {children}
                </h3>
              ),
              p: ({ children }) => (
                <p className="mb-4 leading-relaxed text-foreground/90">
                  {children}
                </p>
              ),
              ul: ({ children }) => (
                <ul className="mb-4 space-y-2">{children}</ul>
              ),
              li: ({ children }) => (
                <li className="flex items-start gap-3 text-foreground/90">
                  <span className="text-mint text-xs mt-1.5 flex-shrink-0">●</span>
                  <span>{children}</span>
                </li>
              ),
              ol: ({ children }) => (
                <ol className="mb-4 space-y-3">{children}</ol>
              ),
              strong: ({ children }) => (
                <strong className="font-semibold text-primary">{children}</strong>
              ),
              em: ({ children }) => (
                <em className="italic text-muted-foreground">{children}</em>
              ),
              blockquote: ({ children }) => (
                <blockquote className="border-l-4 border-accent pl-4 py-2 my-4 bg-accent/10 rounded-r-lg italic text-muted-foreground">
                  {children}
                </blockquote>
              ),
            }}
          >
            {content}
          </ReactMarkdown>
        </div>

        {/* Footer */}
        <div className="px-6 py-4 bg-muted/30 border-t border-border/30 flex items-center justify-between text-sm text-muted-foreground">
          <span className="flex items-center gap-1">
            <ChefIcon className="w-4 h-4" />
            Cuisine Marocaine
          </span>
          <span className="text-primary/60 font-serif italic">Bssa7a!</span>
        </div>
      </div>
    </div>
  );
};

const ChefIcon = ({ className }: { className?: string }) => (
  <svg className={className} viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
    <path d="M6 13.87A4 4 0 0 1 7.41 6a5.11 5.11 0 0 1 1.05-1.54 5 5 0 0 1 7.08 0A5.11 5.11 0 0 1 16.59 6 4 4 0 0 1 18 13.87V21H6Z" />
    <line x1="6" y1="17" x2="18" y2="17" />
  </svg>
);

export default RecipeCard;
