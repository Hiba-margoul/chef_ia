interface UserMessageProps {
  content: string;
}

const UserMessage = ({ content }: UserMessageProps) => {
  return (
    <div className="flex justify-end animate-fade-in">
      <div className="max-w-md bg-primary text-primary-foreground rounded-2xl rounded-br-md px-5 py-3 shadow-warm">
        <p className="text-sm md:text-base">{content}</p>
      </div>
    </div>
  );
};

export default UserMessage;
