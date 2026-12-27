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
  href: https://artifacts.apis.io/leadoptik/hosts/leadoptik-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leadoptik-hosts.yml
- group: other
  href: https://artifacts.apis.io/leadoptik/vendors/leadoptik-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leadoptik-vendors.yml
- group: auth
  href: https://artifacts.apis.io/leadoptik/security/leadoptik-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leadoptik-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leadoptik.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://leadoptik.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-05'
description: LeadOptik is a commercial-stage medical device company based in San Jose, California, developing real-time optical guidance technology (LIA™) for lung cancer biopsies. The company aims to improve diagnostic accuracy by providing high‑resolution imaging at the needle tip, enabling clinicians to confirm lesion targeting during peripheral lung biopsies. LeadOptik leverages advanced optics and AI to deliver microstructure visualization, supporting faster, more reliable cancer detection and reducing repeat procedures.
image: https://cdn.prod.website-files.com/6aa3cf2ffc2bb1db97be18fd/6abfa52cd4759dc511ef5080_opengraph.png
layout: provider
modified: '2026-12-05'
name: LeadOptik
nav: Providers
network: true
overview: LeadOptik is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Medical Devices, Imaging, Lung Cancer, Real-Time Guidance, and Artificial Intelligence.
random_paper: 37
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 12.1
      score: 2.5
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.38
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leadoptik/leadoptik-2026-12-08T224131.png
security:
- kind: domain-security
  name: LeadOptik Domain Security
  slug: leadoptik-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: leadoptik
tags:
- Medical Devices
- Imaging
- Lung Cancer
- Real-Time Guidance
- Artificial Intelligence
website: https://leadoptik.com/
---
