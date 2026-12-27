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
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/apex/security/apex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apex-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tenable.com/products/tenable-one/pricing
- group: commercial
  href: https://artifacts.apis.io/apex/plans/apex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apex-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.tenable.com/
- group: other
  title: ''
  type: Acquisition
  url: https://www.tenable.com/press-releases/tenable-announces-intent-to-acquire-apex-security-to-expand-exposure-management-across-the-ai-attack-surface
- group: other
  title: ''
  type: SuccessorProduct
  url: https://www.tenable.com/products/ai-exposure
- group: company
  title: ''
  type: InvestorProfile
  url: https://www.indexventures.com/companies/apex/
created: '2026-07-17'
description: 'Apex Security was an AI security startup founded in 2023 in Tel Aviv by Matan Derman (CEO) and Tomer Avni (CPO), backed by Sequoia Capital, Index Ventures and angel investors including Sam Altman. Its platform gave enterprises visibility into generative-AI and LLM usage — public tools like ChatGPT and Gemini, Microsoft Copilot, and in-house AI applications — then let them define policy, detect violations and shadow AI, and respond to attacks across the AI attack surface. Tenable announced its intent to acquire Apex on 2025-05-29 and closed the acquisition in June 2025 for approximately $47.8M; the technology was folded into the Tenable One exposure management platform and now ships as Tenable One AI Exposure. Apex no longer operates as an independent company: the apexhq.ai domain has lapsed and was re-registered by an unrelated party on 2026-05-13, and now serves a Namecheap parking page. There is no Apex developer portal, documentation, or public API surface to catalog.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apex.png
layout: provider
modified: '2026-07-19'
name: Apex (Apex Security)
nav: Providers
network: true
overview: 'Apex (Apex Security) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Artificial Intelligence, AI Security, and LLM Security.


  Apex (Apex Security)''s developer surface includes pricing and 6 more developer resources.'
plans:
- name: Apex (Apex Security) Plans Pricing
  plan_count: 15
  slug: apex-plans-pricing
random_paper: 30
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 15.1
      score: 5.2
      weight: 0.15
    base: 12.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.86
  coverage:
    artifact_dirs: 5
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apex/apex-2026-07-25T200553.png
security:
- kind: domain-security
  name: Apex (Apex Security) Domain Security
  slug: apex-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: apex
tags:
- Company
- Security
- Artificial Intelligence
- AI Security
- LLM Security
- Exposure Management
- Acquired
- Israel
website: https://www.tenable.com/
---
