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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/breezm/llms/breezm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/breezm-llms.txt
- group: other
  href: https://artifacts.apis.io/breezm/hosts/breezm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/breezm-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://breezm.com/policy/privacy
- group: start
  title: ''
  type: Login
  url: https://breezm.com/user/signin
- group: auth
  href: https://artifacts.apis.io/breezm/security/breezm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/breezm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://breezm.com
- group: other
  href: https://artifacts.apis.io/breezm/privacy/breezm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/breezm-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://equityzen.com/company/breezm
  reason: no-developer-program
  state: none
created: '2026-10-03'
description: Breezm is a South Korean eyewear company that offers custom 3D‑scanned prescription glasses. Their platform lets users scan their face online, undergo a detailed 12‑step eye exam, and order personalized frames that are produced using 3D printing and laser cutting. The service emphasizes sustainability by reducing material waste and carbon emissions, and provides a 45‑day guarantee with after‑care support. Founded by Seong‑woo Kim and Hyung‑jin Park, Breezm operates retail locations in Seoul and ships internationally, blending technology with fashion to deliver tailored vision solutions.
image: https://breezm.com/img/seo/preview_breezm.png
layout: provider
modified: '2026-10-03'
name: Breezm
nav: Providers
network: true
overview: Breezm is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Eyewear, Custom Glasses, 3D Scanning, and Sustainable.
random_paper: 5
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 15.1
      score: 3.7
      weight: 0.15
    base: 10.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.51
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 8.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/breezm/breezm-2026-11-03T122542.png
security:
- kind: domain-security
  name: Breezm Domain Security
  slug: breezm-domain-security
  summary_line: TLSv1.2 · DMARC
slug: breezm
tags:
- Company
- Eyewear
- Custom Glasses
- 3D Scanning
- Sustainable
website: https://breezm.com
---
