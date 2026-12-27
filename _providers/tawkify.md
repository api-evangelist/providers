---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/tawkify/security/tawkify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tawkify-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tawkify.com/
- group: operate
  title: ''
  type: Support
  url: https://tawkify.com/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://tawkify.com/faq
- group: start
  title: ''
  type: GettingStarted
  url: https://tawkify.com/how-it-works
- group: company
  title: ''
  type: Blog
  url: https://tawkify.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.tawkify.com/onboarding
- group: start
  title: ''
  type: Login
  url: https://app.tawkify.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.tawkify.com/agreement/termsofuse
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.tawkify.com/agreement/privacypolicy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tawkify
- group: company
  title: ''
  type: Press
  url: https://tawkify.com/press
- group: commercial
  href: https://artifacts.apis.io/tawkify/plans/tawkify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tawkify-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tawkify/llms/tawkify-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tawkify-llms.txt
- group: commercial
  href: https://artifacts.apis.io/tawkify/terms/tawkify-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tawkify-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tawkify/privacy/tawkify-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tawkify-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tawkify/eligibility/tawkify-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tawkify-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tawkify/ai-preferences/tawkify-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tawkify-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tawkify/data-license/tawkify-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tawkify-data-license.yml
coverage:
  checked: '2026-08-29'
  detail: Tawkify sells human matchmaking as an end-user consumer service and ships no developer surface at all - api.tawkify.com, developer.tawkify.com and docs.tawkify.com do not resolve, the marketing site's 94-URL sitemap contains no developer or reference page, and the only customer application (app.tawkify.com) is a robots-disallowed private Next.js app that 404s every spec, GraphQL, MCP, agent-card and well-known path probed.
  evidence:
  - status: 0
    url: https://api.tawkify.com/
  - status: 0
    url: https://developer.tawkify.com/
  - status: 404
    url: https://tawkify.com/openapi.json
  - status: 404
    url: https://app.tawkify.com/graphql
  - status: 404
    url: https://app.tawkify.com/.well-known/agent-card.json
  - status: 200
    url: https://app.tawkify.com/robots.txt
  reason: no-developer-program
  state: none
created: '2026-08-29'
description: Tawkify is a US personalized matchmaking service that pairs paying clients with a trained human matchmaker rather than offering a self-service dating app. Founded in 2012 and headquartered in San Francisco, the company screens and hand-selects introductions from a network of several million singles, arranges curated first dates, and collects structured feedback after each match. Packages are sold by consultation through a client experience specialist instead of a published price list. Tawkify operates a consumer web application at app.tawkify.com for onboarding, profiles and match feedback, but publishes no public API, developer portal, SDK or machine-readable contract of any kind; its engineering surface is entirely internal.
image: https://tawkify.com/api/og
layout: provider
modified: '2026-08-29'
name: Tawkify
nav: Providers
network: true
overview: 'Tawkify is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Matchmaking, Online Dating, Relationships, and Consumer Services.


  Tawkify''s developer surface includes support, getting-started guide, engineering blog, signup flow, and 15 more developer resources.'
plans:
- name: Tawkify Plans Pricing
  plan_count: 0
  slug: tawkify-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 17.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.2
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tawkify/tawkify-2026-09-02T162616.png
security:
- kind: domain-security
  name: Tawkify Domain Security
  slug: tawkify-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tawkify
tags:
- Company
- Matchmaking
- Online Dating
- Relationships
- Consumer Services
- Personal Services
- Concierge
website: https://tawkify.com/
---
