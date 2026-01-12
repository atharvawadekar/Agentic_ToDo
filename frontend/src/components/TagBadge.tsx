interface TagBadgeProps {
  tag: string;
}

const tagColors: Record<string, string> = {
  urgent: 'bg-red-100 text-red-700 border-red-200',
  work: 'bg-blue-100 text-blue-700 border-blue-200',
  personal: 'bg-purple-100 text-purple-700 border-purple-200',
  shopping: 'bg-green-100 text-green-700 border-green-200',
  health: 'bg-pink-100 text-pink-700 border-pink-200',
};

export function TagBadge({ tag }: TagBadgeProps) {
  const colorClass = tagColors[tag.toLowerCase()] || 'bg-gray-100 text-gray-700 border-gray-200';

  return (
    <span className={`inline-flex items-center px-2 py-0.5 rounded-full text-xs font-medium border ${colorClass}`}>
      {tag}
    </span>
  );
}
