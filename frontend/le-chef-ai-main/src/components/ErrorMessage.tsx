import { AlertCircle, RefreshCw } from "lucide-react";

interface ErrorMessageProps {
  onRetry?: () => void;
}

const ErrorMessage = ({ onRetry }: ErrorMessageProps) => {
  return (
    <div className="max-w-md animate-fade-in">
      <div className="bg-card rounded-2xl shadow-card border border-destructive/20 p-6 text-center">
        <div className="w-12 h-12 mx-auto mb-4 rounded-full bg-destructive/10 flex items-center justify-center">
          <AlertCircle className="w-6 h-6 text-destructive" />
        </div>
        <h3 className="font-serif font-semibold text-foreground mb-2">
          Oups, le Chef a brûlé le plat !
        </h3>
        <p className="text-sm text-muted-foreground mb-4">
          Une erreur s'est produite. Vérifiez votre connexion et réessayez.
        </p>
        {onRetry && (
          <button
            onClick={onRetry}
            className="inline-flex items-center gap-2 px-4 py-2 bg-primary hover:bg-primary/90 text-primary-foreground rounded-lg text-sm font-medium transition-colors"
          >
            <RefreshCw className="w-4 h-4" />
            Réessayer
          </button>
        )}
      </div>
    </div>
  );
};

export default ErrorMessage;
