export interface Task {
  id: number;
  name: string;
  note: string | null;
  tags: string | null;
  created_at: string;
  due_date: string | null;
  completed: boolean;
}

export interface TaskCreate {
  name: string;
  note?: string;
  tags?: string;
  due_date?: string;
}

export interface TaskUpdate {
  name?: string;
  note?: string;
  tags?: string;
  due_date?: string;
  completed?: boolean;
}

export interface TaskListResponse {
  tasks: Task[];
  total: number;
}
