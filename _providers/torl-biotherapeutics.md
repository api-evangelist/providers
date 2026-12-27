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
  href: https://artifacts.apis.io/torl-biotherapeutics/hosts/torl-biotherapeutics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/torl-biotherapeutics-hosts.yml
- group: other
  href: https://artifacts.apis.io/torl-biotherapeutics/vendors/torl-biotherapeutics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/torl-biotherapeutics-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://torlbio.com/privacy-notice/
- group: auth
  href: https://artifacts.apis.io/torl-biotherapeutics/security/torl-biotherapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/torl-biotherapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://torlbio.com
coverage:
  checked: '2026-12-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found at the provider's API host.
  evidence:
  - status: 0
    url: https://api.torlbio.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: TORL BioTherapeutics LLC is a biopharmaceutical company focused on developing antibody‑based therapies to treat cancer. The firm advances a multi‑asset pipeline through global clinical development, leveraging a partnership with the Slamon Research Lab at UCLA and a seasoned leadership team. TORL aims to improve and extend patients’ lives worldwide by discovering, developing, and commercializing novel oncology therapeutics.
image: https://torlbio.com/wp-content/uploads/2024/06/5daf15e72a6d98091fcd9ed568acb1a8.jpeg
layout: provider
modified: '2026-12-14'
name: Torl Biotherapeutics
nav: Providers
network: true
overview: Torl Biotherapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Oncology, Biopharma, Antibody Therapy, and Clinical Trials.
random_paper: 25
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 12.1
      score: 5.2
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.49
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.5
  provenance:
    mcp: derived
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
  name: Torl Biotherapeutics Domain Security
  slug: torl-biotherapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: torl-biotherapeutics
tags:
- Company
- Oncology
- Biopharma
- Antibody Therapy
- Clinical Trials
- US
website: https://torlbio.com
---
