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
  href: https://artifacts.apis.io/cmbluenergyag/hosts/cmbluenergyag-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cmbluenergyag-hosts.yml
- group: other
  href: https://artifacts.apis.io/cmbluenergyag/vendors/cmbluenergyag-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cmbluenergyag-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cmblu.com/legal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cmblu.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/cmbluenergyag/security/cmbluenergyag-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cmbluenergyag-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cmblu.com
- group: other
  title: ''
  type: x-coverage
  url: https://www.cmblu.com
- group: commercial
  href: https://artifacts.apis.io/cmbluenergyag/terms/cmbluenergyag-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cmbluenergyag-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cmbluenergyag/privacy/cmbluenergyag-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cmbluenergyag-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/cmbluenergyag/data-license/cmbluenergyag-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cmbluenergyag-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.cmblu.com
  - status: 403
    url: https://equityzen.com/company/cmbluenergyag
  reason: no-developer-program
  state: none
created: '2026-10-09'
description: Cmblu Energy AG (CMBLU) is a global deep‑tech company developing SolidFlow batteries – a non‑lithium, water‑based, long‑duration energy storage solution. Their modular, scalable systems target utilities, grid operators, data centers and industrial customers, enabling reliable, cost‑effective power storage for renewable integration and backup. The company is headquartered in Germany and focuses on sustainable, safe battery technology for a decarbonized energy future.
image: https://cdn.prod.website-files.com/69cbaf5e811b5d975e23932c/69e5fb28e72fcf0612bdcd64_1eff3c0428ed61d55129df70dd7280ff_OG.png
layout: provider
modified: '2026-10-09'
name: Cmbluenergyag
nav: Providers
network: true
overview: Cmbluenergyag is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Battery, Storage, Cleantech, and Germany.
random_paper: 21
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 13.2
      score: 10.0
      weight: 0.15
    base: 10.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.88
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 9.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cmbluenergyag/cmbluenergyag-2026-11-03T124626.png
security:
- kind: domain-security
  name: Cmbluenergyag Domain Security
  slug: cmbluenergyag-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cmbluenergyag
tags:
- Energy
- Battery
- Storage
- Cleantech
- Germany
- Company
website: https://www.cmblu.com
---
