---
access_model:
  confidence: high
  label: Self-serve signup with a free tier
  onboarding: self-serve
  pricing: freemium
  public: true
  source:
  - https://ploy.ai/pricing
  - https://docs.ploy.ai/quick-start
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The only public HTTP endpoint Ploy documents. An authenticated inbound ingest endpoint that accepts any well-formed JSON object (up to 1 MB) from an external system — Clay, Stripe, Zapier, or a custom
  name: Ploy Webhook Ingest API
  slug: webhook-ingest
artifact_total: 13
asyncapis:
- description: ''
  name: Ploy Webhooks
  slug: ploy-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/ploy/security/ploy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ploy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ploy/security/ploy-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ploy-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/ploy/well-known/ploy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ploy-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ploy/well-known/ploy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ploy-security.txt
- group: auth
  href: https://artifacts.apis.io/ploy/security/ploy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ploy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ploy/security/ploy-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ploy-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.ploy.ai
- group: design
  href: https://artifacts.apis.io/ploy/conformance/ploy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ploy-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ploy/authentication/ploy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ploy-authentication.yml
- group: design
  href: https://artifacts.apis.io/ploy/conventions/ploy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ploy-conventions.yml
- group: design
  href: https://artifacts.apis.io/ploy/errors/ploy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ploy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ploy/lifecycle/ploy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ploy-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ploy.ai
- group: operate
  href: https://artifacts.apis.io/ploy/changelog/ploy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ploy-changelog.yml
- group: build
  href: https://artifacts.apis.io/ploy/packages/ploy-packages.yml
  title: ''
  type: Packages
  url: packages/ploy-packages.yml
- group: build
  href: https://artifacts.apis.io/ploy/cli/ploy-cli.yml
  title: ''
  type: CLI
  url: cli/ploy-cli.yml
- group: design
  href: https://artifacts.apis.io/ploy/data-model/ploy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ploy-data-model.yml
- group: design
  href: https://artifacts.apis.io/ploy/asyncapi/ploy-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ploy-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/ploy/rate-limits/ploy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ploy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ploy/plans/ploy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ploy-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ploy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/ploy/llms/ploy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ploy-llms.txt
- group: agent
  href: https://artifacts.apis.io/ploy/llms/ploy-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ploy-docs-llms.txt
- group: company
  title: ''
  type: Website
  url: https://ploy.ai
- group: company
  title: ''
  type: Blog
  url: https://ploy.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://ploy.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://ploy.ai
- group: start
  title: ''
  type: Login
  url: https://ploy.ai/workspaces
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ploy.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.ploy.ai/cli
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ploy.ai/cli/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ploy.ai/quick-start
- group: operate
  title: ''
  type: Support
  url: https://docs.ploy.ai/faq
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Ploy-AI
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ploy.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ploy.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/ploy/terms/ploy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ploy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ploy/privacy/ploy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ploy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ploy/compliance/ploy-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ploy-compliance.yml
- group: other
  href: https://artifacts.apis.io/ploy/eligibility/ploy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ploy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ploy/ai-preferences/ploy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ploy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ploy/data-license/ploy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ploy-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://ploy.ai/.well-known/agent-skills/index.json
created: '2026-07-17'
description: 'Ploy is an AI-powered web marketing automation platform that turns a company''s marketing website into a growth channel. Founded in 2025 by former Webflow CTO Bryant Chou, backed by Y Combinator and First Round Capital ($27M), Ploy runs AI agents that build and optimize Astro/Tailwind marketing sites, write copy, run technical SEO and answer-engine optimization, identify visiting companies without cookies, launch ad campaigns, and execute reusable multi-step workflows called Ploybooks. Its programmable surface is deliberately CLI-first rather than REST-first: Ploy publishes no OpenAPI and no public API reference, but it does ship a standalone `ploy` CLI binary (workspaces, sites, publishing, variables and secrets, documents, Ploybooks, databases, Code Sync, and design-system inspection) authenticated by workspace-scoped API tokens for headless CI and remote coding agents, an installable Agent Skills catalog (`ploy skills init`), and one public HTTP endpoint — an authenticated
  inbound webhook ingest at /api/v1/webhook/{endpointSlug} that stores arbitrary JSON and triggers a Ploybook.'
finops:
- has_sources: true
  method: derived
  name: Ploy Finops
  primary_unit: credits
  service_category: ''
  slug: ploy-finops
  template: false
image: https://cdn.ploy.ai/d21bf4ad-2458-43ee-9561-54c28ab0e85f/user/095160ed-og-home-alt.jpg
layout: provider
modified: '2026-08-12'
name: Ploy
nav: Providers
network: true
overview: 'Ploy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Marketing Automation, Artificial Intelligence, and AI Agents.


  The Ploy catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Ploy''s developer surface includes authentication, changelog, CLI, engineering blog, pricing, signup flow, documentation, and 36 more developer resources.'
plans:
- name: Ploy Plans Pricing
  plan_count: 6
  slug: ploy-plans-pricing
- name: Ploy Price Estimates
  plan_count: 0
  slug: ploy-price-estimates
random_paper: 12
rate_limits:
- limit_count: 1
  name: Ploy Rate Limits
  slug: ploy-rate-limits
score:
  band: strong
  composite: 62.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    base: 60.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.23
  coverage:
    artifact_dirs: 31
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 66.9
    discoverability: 73.2
    operational_transparency: 69.0
  previous_composite: 62.2
  provenance:
    conformance: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ploy/ploy-2026-08-17T081308.png
security:
- kind: authentication
  name: Ploy Authentication
  slug: ploy-authentication
  summary_line: http · 3 schemes
- kind: domain-security
  name: Ploy Domain Security
  slug: ploy-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Ploy Vulnerability Disclosure
  slug: ploy-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Ploy Trust Center
  slug: ploy-trust-center
  summary_line: SOC 2 Type II
skill_count: 3
skills:
- name: Edit a Ploy site locally with a coding agent and sync it back
  slug: ploy-code-sync-local-development
  url: https://artifacts.apis.io/ploy/skills/ploy-code-sync-local-development.md
- name: Publish a Ploy site from the CLI
  slug: ploy-publish-a-site
  url: https://artifacts.apis.io/ploy/skills/ploy-publish-a-site.md
- name: Send an event to Ploy and trigger a Ploybook
  slug: ploy-webhook-to-ploybook
  url: https://artifacts.apis.io/ploy/skills/ploy-webhook-to-ploybook.md
slug: ploy
tags:
- Company
- Marketing
- Marketing Automation
- Artificial Intelligence
- AI Agents
- SEO
- Website Builder
- Growth
- Advertising
- Webhook
- CLI
- Agent Skills
website: https://ploy.ai
---
