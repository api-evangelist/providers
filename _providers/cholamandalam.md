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
- group: auth
  href: https://artifacts.apis.io/cholamandalam/security/cholamandalam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cholamandalam-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cholamandalam.com
- group: company
  title: ''
  type: Blog
  url: https://www.cholamandalam.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cholamandalam.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.cholamandalam.com/contact-us
- group: other
  href: https://artifacts.apis.io/cholamandalam/privacy/cholamandalam-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cholamandalam-privacy-policy.yml
created: '2026-07-17'
description: Cholamandalam Investment and Finance Company (Chola) is an Indian non-banking financial company (NBFC) headquartered in Chennai and part of the Murugappa Group (CIN L65993TN1978PLC007576). It provides lending across vehicle finance (commercial vehicles, cars, two-wheelers, three-wheelers, tractors and construction equipment), home loans and loan against property, SME/MSME and business loans, supply chain finance, gold loans, and consumer and personal loans through a branch network across India. No public developer portal, API documentation, or SDKs were found during enrichment; the company operates consumer/branch and mobile-app (Chola One) channels rather than a published developer program. Group affiliates include Chola Securities and the Gaadi Bazaar vehicle marketplace.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cholamandalam.png
layout: provider
modified: '2026-07-18'
name: Cholamandalam
nav: Providers
network: true
overview: 'Cholamandalam is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Lending, Vehicle Finance, and Home Loans.


  Cholamandalam''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.57
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cholamandalam/cholamandalam-2026-07-25T205252.png
security:
- kind: domain-security
  name: Cholamandalam Domain Security
  slug: cholamandalam-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cholamandalam
tags:
- Company
- Financial Services
- Lending
- Vehicle Finance
- Home Loans
- NBFC
- India
- Fintech
website: https://cholamandalam.com
---
