import { create } from "zustand";
import { api, PantryItem } from "@/lib/api";

interface PantryState {
  items: PantryItem[];
  loading: boolean;
  error: string | null;
  fetchItems: () => Promise<void>;
  addItem: (name: string, quantity?: string) => Promise<void>;
  removeItem: (id: number) => Promise<void>;
}

export const usePantryStore = create<PantryState>((set, get) => ({
  items: [],
  loading: false,
  error: null,

  fetchItems: async () => {
    set({ loading: true, error: null });
    try {
      const items = await api.getPantryItems();
      set({ items, loading: false });
    } catch {
      set({ error: "Не удалось загрузить продукты", loading: false });
    }
  },

  addItem: async (name, quantity) => {
    try {
      const item = await api.addPantryItem({ name, quantity });
      set((state) => ({ items: [item, ...state.items] }));
    } catch {
      set({ error: "Не удалось добавить продукт" });
    }
  },

  removeItem: async (id) => {
    try {
      await api.deletePantryItem(id);
      set((state) => ({ items: state.items.filter((i) => i.id !== id) }));
    } catch {
      set({ error: "Не удалось удалить продукт" });
    }
  },
}));
