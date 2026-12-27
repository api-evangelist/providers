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
  href: https://artifacts.apis.io/bolt-biotherapeutics-nas-bolt/hosts/bolt-biotherapeutics-nas-bolt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bolt-biotherapeutics-nas-bolt-hosts.yml
- group: other
  href: https://artifacts.apis.io/bolt-biotherapeutics-nas-bolt/vendors/bolt-biotherapeutics-nas-bolt-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bolt-biotherapeutics-nas-bolt-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.boltbio.com/privacy-notice/
- group: auth
  href: https://artifacts.apis.io/bolt-biotherapeutics-nas-bolt/security/bolt-biotherapeutics-nas-bolt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bolt-biotherapeutics-nas-bolt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://boltbio.com
coverage:
  checked: '2026-12-13'
  detail: The company offers biotech services and does not provide a public developer program or API documentation.
  evidence:
  - status: 200
    url: https://www.boltbio.com/
  reason: no-developer-program
  state: none
created: '2026-12-12'
description: Bolt Biotherapeutics is a biotechnology company focused on developing innovative immuno‑oncology therapies to treat cancer. Based in Redwood City, California, the company leverages its proprietary platform to discover and advance novel biologics targeting the tumor microenvironment. Bolt Biotherapeutics aims to improve patient outcomes through advanced cell‑based and antibody‑based treatments, collaborating with academic and industry partners to accelerate clinical development.
image: https://www.boltbio.com/wp-content/uploads/2020/08/Bolt-Biotherapeutics_Logo-old-logo.png
layout: provider
modified: '2026-12-12'
name: Bolt Biotherapeutics Nas Bolt
nav: Providers
network: true
overview: Bolt Biotherapeutics Nas Bolt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Immuno-Oncology, Cancer, and Redwood City.
random_paper: 14
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 5.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.09
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bolt Biotherapeutics Nas Bolt Domain Security
  slug: bolt-biotherapeutics-nas-bolt-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bolt-biotherapeutics-nas-bolt
tags:
- Biotechnology
- Immuno-Oncology
- Cancer
- Redwood City
website: https://boltbio.com
---
