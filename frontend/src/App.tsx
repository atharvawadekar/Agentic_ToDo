import { useState } from 'react';
import { useTasks } from './hooks/useTasks';
import { TaskList } from './components/TaskList';
import { TaskForm } from './components/TaskForm';
import { Task, TaskCreate, TaskUpdate } from './types/task';

function App() {
  const { tasks, loading, error, createTask, updateTask, deleteTask, toggleComplete } = useTasks();
  const [showForm, setShowForm] = useState(false);
  const [editingTask, setEditingTask] = useState<Task | null>(null);

  const handleSubmit = async (data: TaskCreate | TaskUpdate) => {
    if (editingTask) {
      await updateTask(editingTask.id, data);
      setEditingTask(null);
    } else {
      await createTask(data as TaskCreate);
      setShowForm(false);
    }
  };

  const handleEdit = (task: Task) => {
    setEditingTask(task);
    setShowForm(false);
  };

  const handleCancel = () => {
    setShowForm(false);
    setEditingTask(null);
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 to-slate-100">
      <div className="max-w-2xl mx-auto px-4 py-8">
        <header className="mb-8">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-3xl font-bold text-gray-900">Agentic Todo</h1>
              <p className="mt-1 text-gray-500">Manage your tasks with AI assistance</p>
            </div>
            <button
              onClick={() => {
                setShowForm(true);
                setEditingTask(null);
              }}
              className="inline-flex items-center px-4 py-2 bg-indigo-600 hover:bg-indigo-700 text-white font-medium rounded-lg shadow-sm transition-colors"
            >
              <svg className="w-5 h-5 mr-1.5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 4v16m8-8H4" />
              </svg>
              New Task
            </button>
          </div>
        </header>

        {error && (
          <div className="mb-6 p-4 bg-red-50 border border-red-200 rounded-lg">
            <p className="text-sm text-red-600">{error}</p>
          </div>
        )}

        {(showForm || editingTask) && (
          <div className="mb-6">
            <TaskForm
              task={editingTask}
              onSubmit={handleSubmit}
              onCancel={handleCancel}
            />
          </div>
        )}

        <TaskList
          tasks={tasks}
          loading={loading}
          onToggleComplete={toggleComplete}
          onDelete={deleteTask}
          onEdit={handleEdit}
        />

        <footer className="mt-12 text-center text-sm text-gray-400">
          <p>Powered by FastAPI + React + MCP</p>
        </footer>
      </div>
    </div>
  );
}

export default App;
