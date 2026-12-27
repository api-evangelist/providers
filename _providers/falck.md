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
- group: other
  href: https://artifacts.apis.io/falck/hosts/falck-hosts.yml
  title: ''
  type: Hosts
  url: hosts/falck-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.falck.com/privacy-notice/
- group: company
  title: ''
  type: Newsroom
  url: https://www.falck.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.falck.com/about-us/management/
- group: auth
  href: https://artifacts.apis.io/falck/security/falck-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/falck-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://falck.com
coverage:
  checked: '2026-12-13'
  detail: Falck provides emergency services and does not expose a software API.
  evidence:
  - status: 0
    url: https://api.falck.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-12-13'
description: Falck is a global emergency services and healthcare company founded over a century ago, dedicated to keeping people and societies safe and healthy. They provide ambulance services, healthcare at work and at home, and sustainable healthcare solutions worldwide. Their mission is to improve lives through reliable emergency response, innovative health services, and a commitment to sustainability and safety.
image: https://brandportal.falck.com/asset/c43d4cea-914a-4d0e-b53d-b80c310128d9/Web_4_3/Ambulance_Sweden-7.jpg
layout: provider
modified: '2026-12-13'
name: Falck
nav: Providers
network: true
overview: Falck is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Emergency Services, Safety, and Global.
random_paper: 33
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 12.1
      score: 5.2
      weight: 0.15
    base: 6.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.85
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Falck Domain Security
  slug: falck-domain-security
  summary_line: TLSv1.3 · DMARC
slug: falck
tags:
- Company
- Healthcare
- Emergency Services
- Safety
- Global
- Sustainability
website: https://falck.com
---
