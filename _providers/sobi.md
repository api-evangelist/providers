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
  href: https://artifacts.apis.io/sobi/hosts/sobi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sobi-hosts.yml
- group: other
  href: https://artifacts.apis.io/sobi/vendors/sobi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sobi-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sobi.com/en/terms-use
- group: company
  title: ''
  type: Newsroom
  url: https://www.sobi.com/en/news
- group: auth
  href: https://artifacts.apis.io/sobi/security/sobi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sobi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sobi.com/
- group: commercial
  href: https://artifacts.apis.io/sobi/terms/sobi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sobi-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/sobi/data-license/sobi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sobi-data-license.yml
coverage:
  checked: '2026-10-13'
  detail: Sobi is a biopharmaceutical company that does not expose a public API surface.
  evidence:
  - status: 404
    url: https://api.sobi.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-10-12'
description: Sobi (Swedish Orphan Biovitrum) is a global biopharmaceutical company focused on developing innovative medicines for rare diseases. The company aims to transform the lives of patients with rare and ultra‑rare conditions through a robust pipeline of therapies, extensive research, and collaborations worldwide. Sobi operates from its headquarters in Stockholm, Sweden, and maintains a presence across Europe and the United States, delivering treatments in hematology, immunology, and neurology.
image: https://www.sobi.com/sites/sobi/files/SOBI_logo.svg
layout: provider
modified: '2026-10-12'
name: Sobi (Swedish Orphan Biovitrum)
nav: Providers
network: true
overview: Sobi (Swedish Orphan Biovitrum) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biopharma, Rare Disease, Sweden, and Healthcare.
random_paper: 29
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 12.1
      score: 6.6
      weight: 0.15
    base: 7.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.16
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 7.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sobi/sobi-2026-11-03T143418.png
security:
- kind: domain-security
  name: Sobi (Swedish Orphan Biovitrum) Domain Security
  slug: sobi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sobi
tags:
- Company
- Biopharma
- Rare Disease
- Sweden
- Healthcare
website: https://www.sobi.com/
---
