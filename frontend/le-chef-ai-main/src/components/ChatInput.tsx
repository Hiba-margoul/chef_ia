import { useState, KeyboardEvent } from "react";
import { Send, ChefHat } from "lucide-react";

interface ChatInputProps {
  onSend: (message: string) => void;
  disabled?: boolean;
}

const ChatInput = ({ onSend, disabled }: ChatInputProps) => {
  const [message, setMessage] = useState("");

  const handleSend = () => {
    if (message.trim() && !disabled) {
      onSend(message.trim());
      setMessage("");
    }
  };

  const handleKeyDown = (e: KeyboardEvent<HTMLTextAreaElement>) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  return (
    <div className="w-full max-w-3xl mx-auto">
      <div className="bg-card rounded-2xl shadow-float border border-border/50 p-2 flex items-end gap-2">
        <textarea
          value={message}
          onChange={(e) => setMessage(e.target.value)}
          onKeyDown={handleKeyDown}
          placeholder="J'ai du poulet et des olives, que faire ?"
          disabled={disabled}
          rows={2}
          className="flex-1 bg-transparent resize-none px-4 py-3 text-foreground placeholder:text-muted-foreground/60 focus:outline-none text-base disabled:opacity-50"
        />
        <button
          onClick={handleSend}
          disabled={!message.trim() || disabled}
          className="flex-shrink-0 w-12 h-12 bg-primary hover:bg-primary/90 disabled:bg-muted disabled:cursor-not-allowed rounded-xl flex items-center justify-center text-primary-foreground transition-all duration-200 hover:scale-105 active:scale-95 shadow-warm"
        >
          <ChefHat className="w-5 h-5" />
        </button>
      </div>
      <p className="text-center text-xs text-muted-foreground/60 mt-2">
        Appuyez sur Entrée pour envoyer • Shift+Entrée pour une nouvelle ligne
      </p>
    </div>
  );
};

export default ChatInput;
