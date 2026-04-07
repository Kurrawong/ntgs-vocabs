<script setup lang="ts">
const site = useSiteConfig()
const { navLinks } = useNavigation()
</script>

<template>
  <UHeader class="bg-[#003b49] text-white border-b border-[#002f3a]">
    <template #left>
      <NuxtLink to="/" class="flex items-center gap-3">
        <img
          src="/ntg-logo.png"
          alt="Northern Territory Government"
          class="h-8 w-auto"
        />
        <div class="flex flex-col">
          <span class="font-bold text-lg text-white leading-tight">{{ site.name }}</span>
          <span class="text-xs text-white/70 hidden sm:block">{{ site.tagline }}</span>
        </div>
      </NuxtLink>
    </template>

    <UNavigationMenu :items="navLinks" :ui="{ content: 'z-[60]' }" />

    <template #right>
      <UButton
        to="/search"
        icon="i-heroicons-magnifying-glass"
        color="neutral"
        variant="ghost"
        class="text-white/80 hover:text-white hover:bg-white/10"
        aria-label="Search vocabularies"
      />
      <GitHubAuthButton />
      <UColorModeButton variant="ghost" class="text-white/80 hover:text-white hover:bg-white/10" />
    </template>

    <template #body>
      <UNavigationMenu :items="navLinks" orientation="vertical" class="-mx-2.5" />
    </template>
  </UHeader>
</template>
