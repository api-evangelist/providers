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
  href: https://artifacts.apis.io/cellfe/hosts/cellfe-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cellfe-hosts.yml
- group: other
  href: https://artifacts.apis.io/cellfe/vendors/cellfe-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cellfe-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cellfebiotech.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cellfebiotech.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.cellfebiotech.com/news/
- group: auth
  href: https://artifacts.apis.io/cellfe/security/cellfe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cellfe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cellfebiotech.com/
- group: commercial
  href: https://artifacts.apis.io/cellfe/terms/cellfe-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cellfe-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cellfe/privacy/cellfe-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cellfe-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cellfe/eligibility/cellfe-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cellfe-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cellfe/data-license/cellfe-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cellfe-data-license.yml
coverage:
  checked: '2026-10-07'
  detail: CellFE Biotech website provides no developer program or API documentation.
  evidence:
  - status: 200
    url: https://www.cellfebiotech.com/
  reason: no-developer-program
  state: none
created: '2026-10-07'
description: CellFE is a biotech company focused on transforming cell therapy manufacturing through microfluidics technology, aiming to make advanced treatments affordable and accessible for patients worldwide. The company provides platforms and services that streamline production, reduce costs, and accelerate the delivery of cell-based medicines.
image: https://www.cellfebiotech.com/wp-content/uploads/2025/01/CellFE-Products1.jpg
layout: provider
modified: '2026-10-07'
name: CellFE
nav: Providers
network: true
overview: CellFE is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Cell Therapy, Microfluidics, Healthcare, and Platform.
random_paper: 19
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 10.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.32
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 10.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cellfe/cellfe-2026-11-03T123609.png
security:
- kind: domain-security
  name: CellFE Domain Security
  slug: cellfe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cellfe
tags:
- Biotechnology
- Cell Therapy
- Microfluidics
- Healthcare
- Platform
website: https://www.cellfebiotech.com/
---
