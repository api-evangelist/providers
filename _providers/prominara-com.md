---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for Prominara platform, covering AI visibility features and integrations.
  name: Prominara API
  slug: prominara-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/prominara-com/plans/prominara-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prominara-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/prominara-com/llms/prominara-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prominara-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/prominara-com/well-known/prominara-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prominara-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/prominara-com/hosts/prominara-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prominara-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/prominara-com/vendors/prominara-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/prominara-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prominara.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prominara.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://prominara.com/pricing
- group: start
  title: ''
  type: Login
  url: https://prominara.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://prominara.com/docs
- group: company
  title: ''
  type: Blog
  url: https://prominara.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://prominara.com/docs/getting-started/quick-start
- group: auth
  href: https://artifacts.apis.io/prominara-com/security/prominara-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prominara-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prominara.com/
coverage:
  checked: '2026-11-22'
  detail: API documentation exists but all endpoints require authentication, with no public unauthenticated access.
  evidence:
  - status: 200
    url: https://prominara.com/.well-known/oauth-protected-resource
  reason: auth-required
  state: gated
created: '2026-11-21'
description: Prominara is an AI visibility platform founded in 2023 that helps brands track and improve their presence across generative AI search engines such as ChatGPT, Perplexity, and Google AI. The platform audits websites against 40+ GEO signals, generates llms.txt and schema assets, and provides actionable recommendations to close AI citation gaps. It offers a free audit, real‑time monitoring, and tools for generating AI‑optimized content, aiming to ensure businesses remain visible in AI‑driven answers.
image: https://prominara.com/images/og-image.png
layout: provider
modified: '2026-11-21'
name: Prominara
nav: Providers
network: true
overview: 'Prominara is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Visibility, Marketing, Generative AI, and Platform.


  Prominara''s developer surface includes pricing, documentation, engineering blog, getting-started guide, and 10 more developer resources.'
plans:
- name: Prominara Plans Pricing
  plan_count: 3
  slug: prominara-com-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 17.9
      score: 15.2
      weight: 0.15
    base: 23.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.03
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Prominara Domain Security
  slug: prominara-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: prominara-com
tags:
- Artificial Intelligence
- Visibility
- Marketing
- Generative AI
- Platform
website: https://prominara.com/
---
