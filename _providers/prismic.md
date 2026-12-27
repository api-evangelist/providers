---
access_model:
  confidence: high
  label: Public self-service with a free tier
  onboarding: unknown
  pricing: freemium
  public: true
  source:
  - https://prismic.io/pricing
  - https://prismic.io/dashboard/signup
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.7
  scored_at: '2026-12-26'
api_count: 8
apis:
- description: The Content API is Prismic's primary read surface. It queries published documents from a repository with a bracketed filter language (`q`), orderings, locale selection, link expansion (`fetchLinks`) a
  name: Prismic Content API
  slug: content-api
- description: The Repository API is the gateway to a Prismic repository. A single unauthenticated GET returns the repository's available refs (including the master ref every Content API query needs), its custom typ
  name: Prismic Repository API
  slug: repository-api
- description: 'A read-only GraphQL endpoint for deep and selective fetching of content from a Prismic repository. The schema is generated per repository: every custom type and shared slice produces its own object ty'
  name: Prismic GraphQL API
  slug: graphql-api
- description: The Types API reads and writes a repository's content models — custom types and Slice Machine shared slices — as JSON. It is how content models are backed up, versioned, generated into TypeScript type
  name: Prismic Types API
  slug: types-api
- description: 'The Asset API manages a repository''s media library: list and search assets by keyword, upload a new asset as multipart form data, patch its alt text, notes and credits, or delete it. One asset per req'
  name: Prismic Asset API
  slug: asset-api
- description: The Migration API creates and updates Prismic pages programmatically, using the same document shape the Content API returns. Everything it writes lands in a migration release as a draft for human revi
  name: Prismic Migration API
  slug: migration-api
- description: A single-endpoint beta API that returns every tag used across a repository's pages, including tags on drafts and pages staged in releases, as a flat array. Access is activated on request via the commu
  name: Prismic Tags API
  slug: tags-api
- description: 'A remote, OAuth-protected Model Context Protocol server that lets an AI assistant search, read, create and publish Prismic content in conversation. Sixteen tools across discovery, read and write. MCP '
  name: Prismic MCP Server
  slug: mcp
artifact_total: 20
asyncapis:
- description: ''
  name: Prismic Webhooks
  slug: prismic-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://prismic.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://prismic.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://prismic.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://prismic.io/docs/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://prismic.io/docs/nextjs
- group: operate
  title: ''
  type: Support
  url: https://prismic.io/docs/help-center
- group: operate
  title: ''
  type: HelpCenter
  url: https://community.prismic.io/
- group: company
  title: ''
  type: Blog
  url: https://prismic.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/prismicio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/prismic-io
- group: commercial
  title: ''
  type: Pricing
  url: https://prismic.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://prismic.io/dashboard/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prismic.io/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prismic.io/legal/privacy
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/5743666/TzCHBqbH
- group: operate
  title: ''
  type: ChangeLog
  url: https://prismic.io/updates
- group: operate
  href: https://artifacts.apis.io/prismic/changelog/prismic-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/prismic-changelog.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.prismic.io/
- group: design
  href: https://artifacts.apis.io/prismic/lifecycle/prismic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/prismic-lifecycle.yml
- group: auth
  title: ''
  type: Security
  url: https://prismic.io/legal/security
- group: auth
  href: https://artifacts.apis.io/prismic/security/prismic-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/prismic-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/prismic/security/prismic-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/prismic-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/prismic/security/prismic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prismic-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/prismic/authentication/prismic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prismic-authentication.yml
- group: design
  href: https://artifacts.apis.io/prismic/conventions/prismic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/prismic-conventions.yml
- group: design
  href: https://artifacts.apis.io/prismic/conformance/prismic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prismic-conformance.yml
- group: design
  href: https://artifacts.apis.io/prismic/errors/prismic-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/prismic-error-codes.yml
- group: design
  href: https://artifacts.apis.io/prismic/data-model/prismic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prismic-data-model.yml
- group: build
  href: https://artifacts.apis.io/prismic/packages/prismic-packages.yml
  title: ''
  type: Packages
  url: packages/prismic-packages.yml
- group: build
  href: https://artifacts.apis.io/prismic/packages/prismic-packages.yml
  title: ''
  type: SDKs
  url: packages/prismic-packages.yml
- group: build
  href: https://artifacts.apis.io/prismic/cli/prismic-cli.yml
  title: ''
  type: CLI
  url: cli/prismic-cli.yml
- group: design
  href: https://artifacts.apis.io/prismic/components/prismic-components.yml
  title: ''
  type: Components
  url: components/prismic-components.yml
- group: start
  href: https://artifacts.apis.io/prismic/sandbox/prismic-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/prismic-sandbox.yml
- group: design
  href: https://artifacts.apis.io/prismic/asyncapi/prismic-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/prismic-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/prismic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/prismic/llms/prismic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prismic-llms.txt
- group: agent
  href: https://artifacts.apis.io/prismic/well-known/prismic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prismic-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/prismic/plans/prismic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prismic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/prismic/rate-limits/prismic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/prismic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/prismic/finops/prismic-finops.md
  title: ''
  type: FinOps
  url: finops/prismic-finops.md
- group: commercial
  href: https://artifacts.apis.io/prismic/terms/prismic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prismic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/prismic/privacy/prismic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prismic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/prismic/compliance/prismic-compliance.yml
  title: ''
  type: Attestations
  url: compliance/prismic-compliance.yml
- group: other
  href: https://artifacts.apis.io/prismic/eligibility/prismic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/prismic-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/prismic/ai-preferences/prismic-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/prismic-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/prismicio/skills
created: 2026-06-14
description: 'Prismic is a headless CMS and page builder that lets marketing teams create and manage website content independently while developers work in their preferred stack. Content is modelled as custom types and reusable "slices", authored in a visual Page Builder or locally in Slice Machine, and delivered over a CDN-backed API. Prismic runs seven public HTTP APIs across four hosts: a Content API and Repository API for reads, a beta Tags API, a Types API for content models, an Asset API for the media library, a Migration API for bulk content creation, and a read-only GraphQL endpoint whose schema is generated per repository from the customer''s own content model. Every read is addressed to a content "ref" naming a specific published version. Prismic also ships a first-party CLI, a published Agent Skill, and a remote OAuth-protected MCP server with sixteen tools, and supports Next.js, Nuxt and SvelteKit with first-party rendering components.'
finops:
- has_sources: true
  method: derived
  name: Prismic Finops
  primary_unit: repository
  service_category: ''
  slug: prismic-finops
  template: false
graphqls:
- description: 'generated: ''2026-08-13'''
  name: Prismic GraphQL API
  slug: prismic-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/prismic.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.prismic.io over HTTP requiring OAuth; 16 tools listed.
  name: Prismic MCP Server
  slug: prismic-mcp-server
modified: '2026-08-13'
name: Prismic
nav: Providers
network: true
overview: 'Prismic is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including Types API, and 7 more. Tagged areas include GraphQL, Headless CMS, Content Management, Page Builder, and JAMstack.


  The Prismic catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Prismic''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 39 more developer resources.'
plans:
- name: Prismic Plans Pricing
  plan_count: 7
  slug: prismic-plans-pricing
- name: Prismic Price Estimates
  plan_count: 0
  slug: prismic-price-estimates
random_paper: 39
rate_limits:
- limit_count: 4
  name: Prismic Rate Limits
  slug: prismic-rate-limits
score:
  band: exemplar
  composite: 71.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    base: 68.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.8
  coverage:
    artifact_dirs: 35
    catalog_earned: 67.0
    catalog_earned_first_party: 24.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 18.2
    contract_quality: 45.8
    developer_ergonomics: 90.7
    discoverability: 80.0
    operational_transparency: 83.3
  previous_composite: 71.8
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prismic/prismic-2026-06-20T192117.png
security:
- kind: authentication
  name: Prismic Authentication
  slug: prismic-authentication
  summary_line: apiKey/http/oauth2 · 6 schemes
- kind: domain-security
  name: Prismic Domain Security
  slug: prismic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Prismic Vulnerability Disclosure
  slug: prismic-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Prismic Trust Center
  slug: prismic-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: prismic
  slug: prismic-prismic-cli
  url: https://artifacts.apis.io/prismic/skills/prismic-prismic-cli.md
slug: prismic
tags:
- GraphQL
- Headless CMS
- Content Management
- Page Builder
- JAMstack
- Marketing
- Content Delivery
- Developer Tools
- MCP
- Webhook
- Localization
- Digital Asset Management
website: https://prismic.io
---
