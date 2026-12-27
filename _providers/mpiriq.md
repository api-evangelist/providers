---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/mpiriq/plans/mpiriq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mpiriq-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/mpiriq/security/mpiriq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mpiriq-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/mpiriq/well-known/mpiriq-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mpiriq-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://www.mpiriq.de/
- group: company
  title: ''
  type: About
  url: https://www.mpiriq.de/about
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mpiriq.de/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.mpiriq.de/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mpiriq.de/gdpr
- group: other
  href: https://artifacts.apis.io/mpiriq/privacy/mpiriq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mpiriq-privacy-policy.yml
created: '2026-07-17'
description: MPIRIQ (MPiriQ Science Technologies GmbH) is a Munich-based healthcare software company that automates clinical documentation for medical practices and study centers. Its AI platform structures patient data directly inside existing EMR/PMS systems, runs quality and billing validation checks in the background, and connects real-world care data to clinical research through decentralized, GDPR-compliant pseudonymization. The platform helps practices participate in clinical trials via automated indication screening and patient recruitment, giving physicians time back while opening a research revenue stream. Founded in 2024 and backed by HV Capital and Speedinvest.
image: https://framerusercontent.com/assets/HDjClRrRiKawqcSnQrROYKWzpD0.jpg
layout: provider
modified: '2026-07-20'
name: MPIRIQ
nav: Providers
network: true
overview: 'MPIRIQ is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Tech, Clinical Research, and EMR Integration.


  MPIRIQ''s developer surface includes pricing, support, and 7 more developer resources.'
plans:
- name: MPIRIQ Plans Pricing
  plan_count: 6
  slug: mpiriq-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 12.1
      score: 5.4
      weight: 0.15
    base: 15.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.12
  coverage:
    artifact_dirs: 6
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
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
  previous_composite: 14.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mpiriq/mpiriq-2026-08-07T184416.png
security:
- kind: domain-security
  name: MPIRIQ Domain Security
  slug: mpiriq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mpiriq
tags:
- Company
- Healthcare
- Health Tech
- Clinical Research
- EMR Integration
- Medical Documentation
- GDPR
- Artificial Intelligence
- Germany
website: https://www.mpiriq.de/
---
