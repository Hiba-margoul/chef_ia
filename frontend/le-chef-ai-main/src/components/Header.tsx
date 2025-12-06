import { ChefHat } from "lucide-react";

const Header = () => {
  return (
    <header className="w-full py-6 px-4 border-b border-border/50 bg-card/50 backdrop-blur-sm">
      <div className="max-w-4xl mx-auto text-center">
        <div className="flex items-center justify-center gap-3 mb-2">
          <div className="relative">
            <div className="w-14 h-14 rounded-full bg-primary/10 flex items-center justify-center">
              <ChefHat className="w-8 h-8 text-primary" />
            </div>
            <span className="absolute -top-1 -right-1 text-2xl">🇲🇦</span>
          </div>
        </div>
        <h1 className="text-3xl md:text-4xl font-serif font-bold text-foreground tracking-tight">
          Chef Choumicha AI
        </h1>
        <p className="text-muted-foreground mt-2 text-lg font-light">
          L'art de la cuisine marocaine à portée de main
        </p>
      </div>
    </header>
  );
};

export default Header;
