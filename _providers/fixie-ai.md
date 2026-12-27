---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
api_count: 1
apis:
- description: Fixie (operating as Ultravox) offers a developer‑friendly voice AI platform, but no machine‑readable API contract was found.
  name: Fixie API
  slug: fixie-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/fixie-ai/plans/fixie-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fixie-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/fixie-ai/llms/fixie-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fixie-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/fixie-ai/hosts/fixie-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fixie-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/fixie-ai/packages/fixie-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/fixie-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/fixie-ai/packages/fixie-ai-packages.yml
  title: ''
  type: Packages
  url: packages/fixie-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ultravox.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ultravox.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ultravox.ai/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fixie-ai
- group: company
  title: ''
  type: Blog
  url: https://www.ultravox.ai/blog
- group: auth
  href: https://artifacts.apis.io/fixie-ai/security/fixie-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fixie-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fixie.ai/
created: '2026-10-23'
description: Fixie, now operating as Ultravox, builds real‑time speech‑native voice AI platforms. The company provides developer‑friendly APIs that enable fast, natural conversational experiences, offering primitives for voice agents, pricing tiers, and extensive documentation. Backed by Redpoint Ventures, Ultravox focuses on research and product development to accelerate speech‑to‑speech AI capabilities.
image: https://framerusercontent.com/images/NU41PDn8R4zag1RapkCZFTCTOxM.jpg
layout: provider
modified: '2026-10-23'
name: Fixie
nav: Providers
network: true
overview: 'Fixie is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Voice AI, Real-Time, Speech Native, and Developer API.


  Fixie''s developer surface includes pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Fixie Plans Pricing
  plan_count: 3
  slug: fixie-ai-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 17.9
      score: 10.7
      weight: 0.15
    base: 19.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.05
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.1
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fixie-ai/fixie-ai-2026-11-03T132131.png
security:
- kind: domain-security
  name: Fixie Domain Security
  slug: fixie-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fixie-ai
tags:
- Company
- Voice AI
- Real-Time
- Speech Native
- Developer API
website: https://www.fixie.ai/
---
