import { Sparkles, Flame, Leaf, UtensilsCrossed } from "lucide-react";

interface QuickSuggestionsProps {
  onSelect: (suggestion: string) => void;
  disabled?: boolean;
}

const suggestions = [
  { text: "Tajine de Poulet", icon: Flame },
  { text: "Couscous Express", icon: UtensilsCrossed },
  { text: "Idée Dîner Léger", icon: Leaf },
  { text: "Recette avec Restes", icon: Sparkles },
];

const QuickSuggestions = ({ onSelect, disabled }: QuickSuggestionsProps) => {
  return (
    <div className="flex flex-wrap gap-2 justify-center">
      {suggestions.map((suggestion) => {
        const Icon = suggestion.icon;
        return (
          <button
            key={suggestion.text}
            onClick={() => onSelect(suggestion.text)}
            disabled={disabled}
            className="group flex items-center gap-2 px-4 py-2 bg-card hover:bg-secondary border border-border/50 hover:border-primary/30 rounded-full text-sm font-medium text-muted-foreground hover:text-primary transition-all duration-200 disabled:opacity-50 disabled:cursor-not-allowed shadow-sm hover:shadow-warm"
          >
            <Icon className="w-4 h-4 text-accent group-hover:text-primary transition-colors" />
            {suggestion.text}
          </button>
        );
      })}
    </div>
  );
};

export default QuickSuggestions;
