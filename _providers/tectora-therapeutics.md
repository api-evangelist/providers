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
  href: https://artifacts.apis.io/tectora-therapeutics/hosts/tectora-therapeutics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tectora-therapeutics-hosts.yml
- group: other
  href: https://artifacts.apis.io/tectora-therapeutics/vendors/tectora-therapeutics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tectora-therapeutics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tectora-therapeutics/security/tectora-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tectora-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tectoratx.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://tectoratx.com/
  reason: no-developer-program
  state: none
created: '2026-10-22'
description: Tectora Therapeutics is a biotechnology company focused on developing innovative gene‑editing therapies for rare genetic diseases. Leveraging proprietary CRISPR‑based platforms, the firm aims to deliver precise, durable treatments that address the underlying causes of conditions such as Duchenne muscular dystrophy and cystic fibrosis. The company collaborates with leading academic institutions and pharmaceutical partners to advance its pipeline through pre‑clinical and early clinical stages, emphasizing safety, efficacy, and regulatory compliance. Tectora Therapeutics is headquartered in Austin, Texas, and is backed by venture capital investors including NEA.
image: https://tectoratx.com/og-image.png
layout: provider
modified: '2026-10-22'
name: Tectora Therapeutics
nav: Providers
network: true
overview: Tectora Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Gene Editing, Rare Disease, and Therapeutics.
random_paper: 16
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.05
  coverage:
    artifact_dirs: 7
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
  previous_composite: 3.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tectora-therapeutics/tectora-therapeutics-2026-11-03T144404.png
security:
- kind: domain-security
  name: Tectora Therapeutics Domain Security
  slug: tectora-therapeutics-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: tectora-therapeutics
tags:
- Company
- Biotechnology
- Gene Editing
- Rare Disease
- Therapeutics
website: https://tectoratx.com/
---
