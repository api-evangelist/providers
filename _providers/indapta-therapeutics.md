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
  href: https://artifacts.apis.io/indapta-therapeutics/hosts/indapta-therapeutics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/indapta-therapeutics-hosts.yml
- group: other
  href: https://artifacts.apis.io/indapta-therapeutics/vendors/indapta-therapeutics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/indapta-therapeutics-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://indapta.com/category/blog/
- group: auth
  href: https://artifacts.apis.io/indapta-therapeutics/security/indapta-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/indapta-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://indapta.com/
coverage:
  checked: '2026-12-04'
  detail: Indapta Therapeutics provides biotech therapies and has no public API documentation.
  evidence:
  - status: 200
    url: https://indapta.com/
  reason: not-a-software-company
  state: none
created: '2026-12-04'
description: Indapta Therapeutics is a biotechnology company developing off‑the‑shelf allogeneic FcRγ‑deficient natural killer (G‑NK) cell therapies to treat cancer and autoimmune diseases. Based in Houston, TX and Seattle, WA, the company leverages its universal NK platform derived from healthy donors to create potent, off‑the‑shelf cellular immunotherapies aimed at improving outcomes for patients with malignancies and autoimmune conditions.
layout: provider
modified: '2026-12-04'
name: Indapta Therapeutics
nav: Providers
network: true
overview: 'Indapta Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Cell Therapy, Natural Killer Cells, Cancer, and Autoimmune Diseases.


  Indapta Therapeutics'' developer surface includes engineering blog and 4 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 4.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.24
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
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
  previous_composite: 3.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/indapta-therapeutics/indapta-therapeutics-2026-12-08T220326.png
security:
- kind: domain-security
  name: Indapta Therapeutics Domain Security
  slug: indapta-therapeutics-domain-security
  summary_line: TLSv1.3
slug: indapta-therapeutics
tags:
- Biotechnology
- Cell Therapy
- Natural Killer Cells
- Cancer
- Autoimmune Diseases
- Immunotherapy
- Clinical Trials
website: https://indapta.com/
---
