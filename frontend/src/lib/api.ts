const API_BASE = process.env.NEXT_PUBLIC_API_URL || "";

export interface PantryItem {
  id: number;
  name: string;
  quantity: string | null;
  created_at: string;
}

export interface RecipeCard {
  id: number;
  title: string;
  image: string;
  ready_in_minutes: number;
  used_ingredient_count: number;
  missed_ingredient_count: number;
}

export interface Ingredient {
  name: string;
  amount: string;
  in_pantry: boolean;
}

export interface RecipeStep {
  number: number;
  description: string;
}

export interface RecipeDetail {
  id: number;
  title: string;
  image: string;
  ready_in_minutes: number;
  servings: number;
  summary: string;
  ingredients: Ingredient[];
  steps: RecipeStep[];
}

async function request<T>(path: string, options?: RequestInit): Promise<T> {
  const res = await fetch(`${API_BASE}${path}`, {
    ...options,
    headers: {
      "Content-Type": "application/json",
      ...options?.headers,
    },
  });
  if (!res.ok) {
    throw new Error(`API Error: ${res.status}`);
  }
  if (res.status === 204) return undefined as T;
  return res.json();
}

export const api = {
  getPantryItems: () => request<PantryItem[]>("/api/pantry"),

  addPantryItem: (data: { name: string; quantity?: string }) =>
    request<PantryItem>("/api/pantry", {
      method: "POST",
      body: JSON.stringify(data),
    }),

  deletePantryItem: (id: number) =>
    request<void>(`/api/pantry/${id}`, { method: "DELETE" }),

  searchRecipes: () => request<RecipeCard[]>("/api/recipes/search"),

  getRecipeDetail: (id: number) =>
    request<RecipeDetail>(`/api/recipes/${id}`),
};
