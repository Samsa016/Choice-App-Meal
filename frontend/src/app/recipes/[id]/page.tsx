"use client";

import { useState, useEffect } from "react";
import { useParams } from "next/navigation";
import Link from "next/link";
import Image from "next/image";
import { api, RecipeDetail } from "@/lib/api";

export default function RecipeDetailPage() {
  const params = useParams();
  const recipeId = Number(params.id);

  const [recipe, setRecipe] = useState<RecipeDetail | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const load = async () => {
      try {
        const data = await api.getRecipeDetail(recipeId);
        setRecipe(data);
      } catch {
        setError("Рецепт не найден");
      } finally {
        setLoading(false);
      }
    };
    load();
  }, [recipeId]);

  if (loading) {
    return (
      <div className="min-h-dvh">
        <div className="shimmer h-72 w-full bg-white/5" />
        <div className="space-y-3 p-5">
          <div className="shimmer h-8 w-3/4 rounded bg-white/5" />
          <div className="shimmer h-4 w-full rounded bg-white/5" />
          <div className="shimmer h-4 w-2/3 rounded bg-white/5" />
        </div>
      </div>
    );
  }

  if (error || !recipe) {
    return (
      <div className="flex min-h-dvh flex-col items-center justify-center px-5 text-center">
        <div className="mb-4 flex h-16 w-16 items-center justify-center rounded-2xl bg-red-500/10">
          <span className="text-3xl">😕</span>
        </div>
        <p className="mb-6 text-slate-400">{error || "Что-то пошло не так"}</p>
        <Link href="/recipes" className="btn-secondary">
          Назад к рецептам
        </Link>
      </div>
    );
  }

  const inPantry = recipe.ingredients.filter((i) => i.in_pantry);
  const missing = recipe.ingredients.filter((i) => !i.in_pantry);

  return (
    <div className="min-h-dvh pb-10">
      {/* Hero Image */}
      <div className="relative h-72 w-full">
        <Image
          src={recipe.image}
          alt={recipe.title}
          fill
          className="object-cover"
          priority
          sizes="100vw"
        />
        <div className="absolute inset-0 bg-gradient-to-t from-surface via-surface/30 to-transparent" />

        {/* Back button */}
        <Link
          href="/recipes"
          className="absolute left-4 top-4 flex h-10 w-10 items-center justify-center rounded-xl bg-black/40 text-white backdrop-blur-sm transition-colors active:scale-90"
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
      </div>

      {/* Content */}
      <div className="relative -mt-12 mx-auto max-w-lg px-5">
        <div className="animate-slide-up">
          <h1 className="mb-3 text-2xl font-bold text-white">{recipe.title}</h1>

          {/* Meta pills */}
          <div className="mb-5 flex flex-wrap gap-2">
            <span className="glass-card-light flex items-center gap-1.5 px-3 py-1.5 text-xs font-medium text-slate-300">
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
              {recipe.ready_in_minutes} минут
            </span>
            <span className="glass-card-light flex items-center gap-1.5 px-3 py-1.5 text-xs font-medium text-slate-300">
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
                  d="M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0z"
                />
              </svg>
              {recipe.servings} порц.
            </span>
          </div>

          {/* Summary */}
          <p className="mb-6 text-sm leading-relaxed text-slate-400">
            {recipe.summary}
          </p>

          {/* Ingredients */}
          <section className="mb-8">
            <h2 className="mb-4 text-lg font-bold text-white">Ингредиенты</h2>

            {inPantry.length > 0 && (
              <div className="mb-3">
                <p className="mb-2 text-xs font-medium uppercase tracking-wider text-brand-400">
                  ✓ Есть в кладовой
                </p>
                <div className="space-y-2">
                  {inPantry.map((ing) => (
                    <div
                      key={ing.name}
                      className="flex items-center gap-3 rounded-xl border border-brand-500/20 bg-brand-500/5 px-4 py-3"
                    >
                      <span className="flex h-6 w-6 items-center justify-center rounded-full bg-brand-500/20">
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
                            strokeWidth={3}
                            d="M5 13l4 4L19 7"
                          />
                        </svg>
                      </span>
                      <span className="flex-1 text-sm text-white">
                        {ing.name}
                      </span>
                      <span className="text-xs text-slate-400">
                        {ing.amount}
                      </span>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {missing.length > 0 && (
              <div>
                <p className="mb-2 text-xs font-medium uppercase tracking-wider text-amber-400">
                  ✗ Нужно докупить
                </p>
                <div className="space-y-2">
                  {missing.map((ing) => (
                    <div
                      key={ing.name}
                      className="flex items-center gap-3 rounded-xl border border-amber-500/20 bg-amber-500/5 px-4 py-3"
                    >
                      <span className="flex h-6 w-6 items-center justify-center rounded-full bg-amber-500/20">
                        <svg
                          xmlns="http://www.w3.org/2000/svg"
                          className="h-3.5 w-3.5 text-amber-400"
                          fill="none"
                          viewBox="0 0 24 24"
                          stroke="currentColor"
                        >
                          <path
                            strokeLinecap="round"
                            strokeLinejoin="round"
                            strokeWidth={2}
                            d="M3 3h2l.4 2M7 13h10l4-8H5.4M7 13L5.4 5M7 13l-2.293 2.293c-.63.63-.184 1.707.707 1.707H17m0 0a2 2 0 100 4 2 2 0 000-4zm-8 2a2 2 0 100 4 2 2 0 000-4z"
                          />
                        </svg>
                      </span>
                      <span className="flex-1 text-sm text-white">
                        {ing.name}
                      </span>
                      <span className="text-xs text-slate-400">
                        {ing.amount}
                      </span>
                    </div>
                  ))}
                </div>
              </div>
            )}
          </section>

          {/* Steps */}
          <section>
            <h2 className="mb-4 text-lg font-bold text-white">
              Приготовление
            </h2>
            <div className="space-y-4">
              {recipe.steps.map((step) => (
                <div key={step.number} className="flex gap-4">
                  <div className="flex h-8 w-8 shrink-0 items-center justify-center rounded-full bg-brand-500/15 text-sm font-bold text-brand-400">
                    {step.number}
                  </div>
                  <p className="flex-1 pt-1 text-sm leading-relaxed text-slate-300">
                    {step.description}
                  </p>
                </div>
              ))}
            </div>
          </section>
        </div>
      </div>
    </div>
  );
}
