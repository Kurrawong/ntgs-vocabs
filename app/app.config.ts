export default defineAppConfig({
  ui: {
    colors: {
      primary: 'teal',
      neutral: 'slate',
    },
  },
  site: {
    name: 'NTGS Vocabularies',
    icon: 'i-heroicons-globe-alt',
    tagline: 'Northern Territory Geological Survey vocabularies',
    footerText: 'Northern Territory Government',
    footerLinks: [
      { label: 'Home', href: '/' },
      { label: 'NTGS', href: 'https://resourcingtheterritory.nt.gov.au/northern-territory-geological-survey-ntgs' },
    ],
    siteHeaderBreadcrumbs: true,
  },
})
