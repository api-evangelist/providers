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
  href: https://artifacts.apis.io/lumilens/security/lumilens-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lumilens-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lumilens.com/
- group: company
  title: ''
  type: Blog
  url: https://lumilens.com/news-insights
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lumilens.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lumilens.com/privacy
- group: agent
  href: https://artifacts.apis.io/lumilens/llms/lumilens-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lumilens-llms.txt
- group: commercial
  href: https://artifacts.apis.io/lumilens/plans/lumilens-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lumilens-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/lumilens/terms/lumilens-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lumilens-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lumilens/privacy/lumilens-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lumilens-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lumilens/eligibility/lumilens-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lumilens-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/lumilens/data-license/lumilens-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lumilens-data-license.yml
coverage:
  checked: '2026-08-25'
  detail: Lumilens sells physical co-packaged and near-packaged optics silicon direct to hyperscalers under negotiated supply agreements, and eleven months after registering a GitHub org it has published zero repositories and lumilens.com is still a five-page Webflow recruiting site whose own footer Blog link is hidden and 404s.
  evidence:
  - status: 404
    url: https://lumilens.com/developers
  - status: 404
    url: https://lumilens.com/openapi.json
  - status: 404
    url: https://lumilens.com/.well-known/agent-card.json
  - status: 0
    url: https://api.lumilens.com/
  reason: not-a-software-company
  state: none
created: '2026-08-25'
description: Lumilens is a San Jose, California photonics company building optical interconnect silicon for AI data centers. Founded in 2024 by Ankur Singla (previously Contrail Systems and Volterra) with Ted Schmidt, Samuel Liu, Ritesh Kapahi and Dave Friedman, it designs co-packaged optics (CPO) and near-packaged optics (NPO) devices that let hyperscalers replace copper interconnect with fiber at 800Gb/s, 1.6Tb/s and beyond, attacking the connectivity bottleneck that now limits GPU cluster scaling more than compute does. The company emerged from stealth in August 2026 with more than $900M raised — including a $700M Series C at a $5.51B valuation led by Atreides Management, Bain Capital Ventures, Meritech, Seligman Ventures and Spark Capital — and says it is already shipping production optical interconnect into hyperscale AI data centers under a multi-billion-dollar customer agreement. Its product is physical silicon sold direct to a small set of very large buyers; as of this profile it
  publishes no developer program, API, SDK or machine-readable contract of any kind, and lumilens.com is still an interim recruiting and news site.
image: https://cdn.prod.website-files.com/68aa10a8e6f4d59001f9f05d/68b6c01786ae316e23307b57_Favicon-256x256.png
layout: provider
modified: '2026-08-25'
name: Lumilens
nav: Providers
network: true
overview: 'Lumilens is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Photonics, Optical Networking, Interconnect, and Semiconductors.


  Lumilens'' developer surface includes engineering blog and 10 more developer resources.'
plans:
- name: Lumilens Plans Pricing
  plan_count: 0
  slug: lumilens-plans-pricing
random_paper: 33
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 11.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.05
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lumilens/lumilens-2026-09-02T150332.png
security:
- kind: domain-security
  name: Lumilens Domain Security
  slug: lumilens-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lumilens
tags:
- Company
- Photonics
- Optical Networking
- Interconnect
- Semiconductors
- Silicon Photonics
- Data Center
- Artificial Intelligence
- Hardware
website: https://lumilens.com/
---
