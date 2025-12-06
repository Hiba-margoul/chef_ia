import { useState, useEffect } from "react";

const loadingMessages = [
  "Le Chef mijote votre recette...",
  "Hachage des herbes fraîches...",
  "Préparation des épices...",
  "Sélection des meilleurs ingrédients...",
  "Ajout d'une pincée de safran...",
  "Le tajine chauffe doucement...",
];

const LoadingState = () => {
  const [messageIndex, setMessageIndex] = useState(0);

  useEffect(() => {
    const interval = setInterval(() => {
      setMessageIndex((prev) => (prev + 1) % loadingMessages.length);
    }, 2000);
    return () => clearInterval(interval);
  }, []);

  return (
    <div className="max-w-md animate-fade-in">
      <div className="bg-card rounded-2xl shadow-card border border-border/50 p-6">
        {/* Tajine animation */}
        <div className="flex justify-center mb-4">
          <div className="relative">
            {/* Steam effect */}
            <div className="absolute -top-4 left-1/2 -translate-x-1/2 flex gap-1">
              <div className="w-1.5 h-6 bg-gradient-to-t from-muted-foreground/30 to-transparent rounded-full animate-steam" style={{ animationDelay: "0s" }} />
              <div className="w-1.5 h-8 bg-gradient-to-t from-muted-foreground/30 to-transparent rounded-full animate-steam" style={{ animationDelay: "0.3s" }} />
              <div className="w-1.5 h-6 bg-gradient-to-t from-muted-foreground/30 to-transparent rounded-full animate-steam" style={{ animationDelay: "0.6s" }} />
            </div>
            {/* Tajine pot */}
            <div className="animate-simmer">
              <svg width="64" height="64" viewBox="0 0 64 64" fill="none" className="text-primary">
                {/* Lid */}
                <path
                  d="M32 8C32 8 24 16 24 24H40C40 16 32 8 32 8Z"
                  fill="currentColor"
                  fillOpacity="0.2"
                  stroke="currentColor"
                  strokeWidth="2"
                />
                {/* Base */}
                <ellipse cx="32" cy="44" rx="20" ry="8" fill="currentColor" fillOpacity="0.3" stroke="currentColor" strokeWidth="2" />
                <path
                  d="M12 44C12 44 12 52 32 52C52 52 52 44 52 44"
                  stroke="currentColor"
                  strokeWidth="2"
                  fill="currentColor"
                  fillOpacity="0.2"
                />
                {/* Lid handle */}
                <circle cx="32" cy="8" r="3" fill="currentColor" />
              </svg>
            </div>
          </div>
        </div>

        {/* Loading text */}
        <p className="text-center text-muted-foreground font-medium animate-pulse-warm">
          {loadingMessages[messageIndex]}
        </p>

        {/* Progress dots */}
        <div className="flex justify-center gap-2 mt-4">
          {[0, 1, 2].map((i) => (
            <div
              key={i}
              className="w-2 h-2 rounded-full bg-primary/40 animate-pulse"
              style={{ animationDelay: `${i * 0.2}s` }}
            />
          ))}
        </div>
      </div>
    </div>
  );
};

export default LoadingState;
