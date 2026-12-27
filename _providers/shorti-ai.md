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
- description: Shorti provides AI‑powered trend data and brief generation endpoints accessible via its developer portal.
  name: Shorti API
  slug: shorti-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/shorti-ai/plans/shorti-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shorti-ai-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/shorti-ai/security/shorti-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/shorti-ai-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/shorti-ai/llms/shorti-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shorti-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/shorti-ai/hosts/shorti-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shorti-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/shorti-ai/vendors/shorti-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shorti-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/shorti-ai/security/shorti-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/shorti-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/shorti-ai/security/shorti-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shorti-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shorti.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://shorti.ai/en/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://shorti.ai/en/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shorti.ai/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shorti.ai/en/privacy
coverage:
  checked: '2026-11-24'
  detail: Developer portal pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://shorti.ai/en
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-24'
description: Shorti is a Korean‑based AI‑powered platform that surfaces viral short‑form video trends, generates brief product descriptions, and offers campaign tools for brands. Users can explore trending clips, create AI‑driven briefs, and launch marketing campaigns. The service integrates with ChatGPT and Claude, providing API endpoints for developers to access trend data and brief generation. Shorti aims to help brands understand meme propagation and leverage short‑video content for market insights.
image: https://shorti.kr/landing/og-ko.77342800d3c3.jpg
layout: provider
modified: '2026-11-24'
name: Shorti
nav: Providers
network: true
overview: 'Shorti is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketing, Video, Trend Analysis, and Korean.


  Shorti''s developer surface includes documentation, pricing, and 10 more developer resources.'
plans:
- name: Shorti Plans Pricing
  plan_count: 7
  slug: shorti-ai-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.94
      facet: regulatory
      mean: 15.1
      score: 21.4
      weight: 0.15
    base: 19.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.69
  coverage:
    artifact_dirs: 10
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
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Shorti Domain Security
  slug: shorti-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Shorti Vulnerability Disclosure
  slug: shorti-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: shorti-ai
tags:
- Artificial Intelligence
- Marketing
- Video
- Trend Analysis
- Korean
website: https://shorti.ai/
---
