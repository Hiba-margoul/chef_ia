import { useState, useRef, useEffect } from "react";
import Header from "@/components/Header";
import ChatInput from "@/components/ChatInput";
import QuickSuggestions from "@/components/QuickSuggestions";
import UserMessage from "@/components/UserMessage";
import RecipeCard from "@/components/RecipeCard";
import LoadingState from "@/components/LoadingState";
import ErrorMessage from "@/components/ErrorMessage";
import { generateRecipe } from "@/lib/api";
import { Utensils } from "lucide-react";

interface Message {
  id: string;
  type: "user" | "assistant" | "error";
  content: string;
}

const Index = () => {
  const [messages, setMessages] = useState<Message[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [lastPrompt, setLastPrompt] = useState("");
  const messagesEndRef = useRef<HTMLDivElement>(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages, isLoading]);

  const handleSendMessage = async (prompt: string) => {
    setLastPrompt(prompt);
    
    // Add user message
    const userMessage: Message = {
      id: Date.now().toString(),
      type: "user",
      content: prompt,
    };
    setMessages((prev) => [...prev, userMessage]);
    setIsLoading(true);

    try {
      const response = await generateRecipe(prompt);
      const assistantMessage: Message = {
        id: (Date.now() + 1).toString(),
        type: "assistant",
        content: response.recipe,
      };
      setMessages((prev) => [...prev, assistantMessage]);
    } catch (error) {
      console.error("Error generating recipe:", error);
      const errorMessage: Message = {
        id: (Date.now() + 1).toString(),
        type: "error",
        content: "error",
      };
      setMessages((prev) => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  const handleRetry = () => {
    if (lastPrompt) {
      // Remove the last error message
      setMessages((prev) => prev.slice(0, -1));
      handleSendMessage(lastPrompt);
    }
  };

  return (
    <div className="min-h-screen bg-background zellige-pattern flex flex-col">
      <Header />

      {/* Chat area */}
      <main className="flex-1 overflow-y-auto">
        <div className="max-w-4xl mx-auto px-4 py-6">
          {messages.length === 0 ? (
            <div className="flex flex-col items-center justify-center py-16 animate-fade-in">
              <div className="w-20 h-20 rounded-full bg-primary/10 flex items-center justify-center mb-6">
                <Utensils className="w-10 h-10 text-primary" />
              </div>
              <h2 className="text-2xl font-serif font-semibold text-foreground mb-2 text-center">
                Bienvenue dans ma cuisine !
              </h2>
              <p className="text-muted-foreground text-center max-w-md mb-8">
                Dites-moi ce que vous avez dans votre frigo ou ce dont vous avez envie, et je vous prépare une recette marocaine authentique.
              </p>
              <QuickSuggestions onSelect={handleSendMessage} disabled={isLoading} />
            </div>
          ) : (
            <div className="space-y-6">
              {messages.map((message) => (
                <div key={message.id}>
                  {message.type === "user" && <UserMessage content={message.content} />}
                  {message.type === "assistant" && <RecipeCard content={message.content} />}
                  {message.type === "error" && <ErrorMessage onRetry={handleRetry} />}
                </div>
              ))}
              {isLoading && <LoadingState />}
              <div ref={messagesEndRef} />
            </div>
          )}
        </div>
      </main>

      {/* Input area */}
      <footer className="sticky bottom-0 bg-gradient-to-t from-background via-background to-transparent pt-6 pb-6 px-4">
        {messages.length > 0 && (
          <div className="max-w-3xl mx-auto mb-4">
            <QuickSuggestions onSelect={handleSendMessage} disabled={isLoading} />
          </div>
        )}
        <ChatInput onSend={handleSendMessage} disabled={isLoading} />
      </footer>
    </div>
  );
};

export default Index;
