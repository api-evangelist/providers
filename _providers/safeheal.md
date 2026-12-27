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
  href: https://artifacts.apis.io/safeheal/hosts/safeheal-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/safeheal-hosts.yml
- group: other
  href: https://artifacts.apis.io/safeheal/vendors/safeheal-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/safeheal-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.safeheal.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.safeheal.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.safeheal.com/team/karl-blohm/
- group: auth
  href: https://artifacts.apis.io/safeheal/security/safeheal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/safeheal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.safeheal.com
coverage:
  checked: '2026-12-19'
  detail: Developers page returns 404, no API documentation or spec found.
  evidence:
  - status: 404
    url: https://www.safeheal.com/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: SafeHeal is a clinical‑stage medical device manufacturer focused on developing anastomosis protection technologies for colorectal surgery. Their flagship product, Colovac, aims to reduce complications and improve recovery outcomes for patients undergoing colorectal procedures. The company operates in both the United States and France, with offices in Tampa, FL and Paris. SafeHeal engages in clinical studies, publishes research findings, and provides detailed product information for clinicians and patients.
image: https://www.safeheal.com/wp-content/uploads/2019/09/safeheal-patients-2.jpg
layout: provider
modified: '2026-12-18'
name: Safeheal
nav: Providers
network: true
overview: Safeheal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Medical Devices, Colorectal Surgery, Clinical Stage, US, and France.
random_paper: 25
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 6.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.65
  coverage:
    artifact_dirs: 8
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
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Safeheal Domain Security
  slug: safeheal-domain-security
  summary_line: TLSv1.3 · DMARC
slug: safeheal
tags:
- Medical Devices
- Colorectal Surgery
- Clinical Stage
- US
- France
website: https://www.safeheal.com
---
