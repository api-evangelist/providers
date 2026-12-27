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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API not publicly documented; access requires authentication via login page.
  name: Wondel.ai API
  slug: wondelai-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/wondel-ai/llms/wondel-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wondel-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/wondel-ai/well-known/wondel-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wondel-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/wondel-ai/hosts/wondel-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wondel-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/wondel-ai/vendors/wondel-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wondel-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.wondel.ai/login
- group: auth
  href: https://artifacts.apis.io/wondel-ai/security/wondel-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wondel-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wondel.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://wondel.ai/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wondel.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wondel.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wondelai
- group: operate
  title: ''
  type: Support
  url: https://wondel.ai/contact
created: '2026-11-28'
description: Wondel.ai sp. z o.o. is a Warsaw‑based product company that designs, builds and operates its own AI services. It offers specialized AI assistants for conversation (czat.ai), image generation (obrazki.ai), audio transcription (skryba.ai), and collaborative AI workspaces (czat.pro). Founded in 2023 by Michał Jaskólski, the company focuses on Polish‑language AI products, operates under EU GDPR, and provides open tools for coding agents. All products are owned and run by a single team in Warsaw.
image: https://wondel.ai/og/wondel.ai.png
layout: provider
modified: '2026-11-28'
name: Wondel.ai
nav: Providers
network: true
overview: 'Wondel.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Product Company, Warsaw, Polish, and Conversational AI.


  Wondel.ai''s developer surface includes documentation, support, and 10 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 17.9
      score: 9.0
      weight: 0.15
    base: 16.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.13
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - poland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wondel.ai Domain Security
  slug: wondel-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: wondel-ai
tags:
- Artificial Intelligence
- Product Company
- Warsaw
- Polish
- Conversational AI
website: https://wondel.ai/
---
