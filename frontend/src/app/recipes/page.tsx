"use client";

import { useState, useEffect } from "react";
import Link from "next/link";
import Image from "next/image";
import { api, RecipeCard } from "@/lib/api";

function RecipeCardSkeleton() {
  return (
    <div className="glass-card overflow-hidden">
      <div className="shimmer h-44 w-full bg-white/5" />
      <div className="p-4 space-y-2">
        <div className="shimmer h-5 w-3/4 rounded bg-white/5" />
        <div className="shimmer h-4 w-1/2 rounded bg-white/5" />
      </div>
    </div>
  );
}

export default function RecipesPage() {
  const [recipes, setRecipes] = useState<RecipeCard[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const load = async () => {
      try {
        const data = await api.searchRecipes();
        setRecipes(data);
      } catch {
        setError("Не удалось загрузить рецепты");
      } finally {
        setLoading(false);
      }
    };
    load();
  }, []);

  return (
    <div className="flex min-h-dvh flex-col pb-8">
      {/* Header */}
      <header className="sticky top-0 z-30 border-b border-white/5 bg-surface/80 backdrop-blur-xl">
        <div className="mx-auto flex max-w-lg items-center gap-3 px-5 py-4">
          <Link
            href="/"
            className="flex h-10 w-10 items-center justify-center rounded-xl bg-white/5 text-slate-400 transition-colors hover:bg-white/10 active:scale-90"
          >
            <svg
              xmlns="http://www.w3.org/2000/svg"
              className="h-5 w-5"
              fill="none"
              viewBox="0 0 24 24"
              stroke="currentColor"
            >
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                strokeWidth={2}
                d="M15 19l-7-7 7-7"
              />
            </svg>
          </Link>
          <div>
            <h1 className="text-lg font-bold text-white">Рецепты</h1>
            <p className="text-xs text-slate-500">
              Из ваших продуктов
            </p>
          </div>
        </div>
      </header>

      {/* Content */}
      <main className="mx-auto w-full max-w-lg flex-1 px-5 pt-5">
        {loading ? (
          <div className="grid grid-cols-1 gap-4">
            {[1, 2, 3].map((i) => (
              <RecipeCardSkeleton key={i} />
            ))}
          </div>
        ) : error ? (
          <div className="flex flex-col items-center py-20 text-center">
            <div className="mb-4 flex h-16 w-16 items-center justify-center rounded-2xl bg-red-500/10">
              <span className="text-3xl">⚠️</span>
            </div>
            <p className="text-slate-400">{error}</p>
            <Link href="/" className="btn-secondary mt-6">
              Назад к кладовой
            </Link>
          </div>
        ) : recipes.length === 0 ? (
          <div className="flex flex-col items-center py-20 text-center">
            <div className="mb-4 flex h-16 w-16 items-center justify-center rounded-2xl bg-brand-500/10">
              <span className="text-3xl">🍳</span>
            </div>
            <h2 className="mb-2 text-lg font-bold text-white">
              Рецепты не найдены
            </h2>
            <p className="max-w-xs text-sm text-slate-400">
              Попробуйте добавить больше продуктов в вашу кладовую
            </p>
            <Link href="/" className="btn-secondary mt-6">
              Добавить продукты
            </Link>
          </div>
        ) : (
          <div className="grid grid-cols-1 gap-4">
            {recipes.map((recipe, index) => (
              <Link
                key={recipe.id}
                href={`/recipes/${recipe.id}`}
                className="glass-card group overflow-hidden transition-all duration-300 hover:border-white/20 active:scale-[0.98] animate-slide-up"
                style={{ animationDelay: `${index * 80}ms` }}
              >
                <div className="relative h-44 w-full overflow-hidden">
                  <Image
                    src={recipe.image}
                    alt={recipe.title}
                    fill
                    className="object-cover transition-transform duration-500 group-hover:scale-105"
                    sizes="(max-width: 512px) 100vw, 512px"
                  />
                  <div className="absolute inset-0 bg-gradient-to-t from-black/60 via-transparent to-transparent" />
                  <div className="absolute bottom-3 left-3 flex items-center gap-1.5 rounded-lg bg-black/40 px-2.5 py-1 backdrop-blur-sm">
                    <svg
                      xmlns="http://www.w3.org/2000/svg"
                      className="h-3.5 w-3.5 text-brand-400"
                      fill="none"
                      viewBox="0 0 24 24"
                      stroke="currentColor"
                    >
                      <path
                        strokeLinecap="round"
                        strokeLinejoin="round"
                        strokeWidth={2}
                        d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"
                      />
                    </svg>
                    <span className="text-xs font-medium text-white">
                      {recipe.ready_in_minutes} мин
                    </span>
                  </div>
                </div>
                <div className="p-4">
                  <h3 className="mb-2 font-bold text-white line-clamp-1">
                    {recipe.title}
                  </h3>
                  <div className="flex items-center gap-3 text-xs">
                    <span className="flex items-center gap-1 text-brand-400">
                      <span className="inline-block h-2 w-2 rounded-full bg-brand-400" />
                      Есть: {recipe.used_ingredient_count}
                    </span>
                    {recipe.missed_ingredient_count > 0 && (
                      <span className="flex items-center gap-1 text-amber-400">
                        <span className="inline-block h-2 w-2 rounded-full bg-amber-400" />
                        Докупить: {recipe.missed_ingredient_count}
                      </span>
                    )}
                  </div>
                </div>
              </Link>
            ))}
          </div>
        )}
      </main>
    </div>
  );
}
