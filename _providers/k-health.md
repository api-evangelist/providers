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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://khealth.com/press
- group: company
  title: ''
  type: Website
  url: https://khealth.com/
- group: company
  title: ''
  type: About
  url: https://khealth.com/k-health-about-k
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://khealth.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://khealth.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://khealth.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/khealth
- group: auth
  href: https://artifacts.apis.io/k-health/security/k-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/k-health-domain-security.yml
- group: other
  href: https://artifacts.apis.io/k-health/privacy/k-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/k-health-privacy-policy.yml
created: '2026-07-17'
description: K Health is a clinical AI and virtual primary care company founded in 2016 and headquartered in New York City. Its platform pairs an AI-led symptom investigation and intake engine with a 24/7 team of credentialed clinicians to deliver primary care, urgent care, mental health, and medical weight management. K Health licenses its clinical AI to health systems — including Cedars-Sinai, Mayo Clinic, Hackensack Meridian Health, Hartford HealthCare, Mass General Brigham, and Northwell Health — where it triages patients, combines intake with EMR data (Epic/MyChart), and automates clinical documentation. The company has raised more than $380M and was valued at roughly $900M as of 2024. K Health is a B2B2C consumer health application with no public developer API; integrations are handled through partners such as Health Gorilla for lab ordering. This profile was surfaced as a ggv-capital portfolio lead and enriched with verified public identity, link, and domain-security signals.
image: https://images.ctfassets.net/xjguvgiou493/5QaOUQy7l5qjFFKB4Jpz48/aaafc6453f5f64b613c141ffcc03f7bd/khealth-logo.svg
layout: provider
modified: '2026-10-06'
name: K Health
nav: Providers
network: true
overview: 'K Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Telehealth, and Clinical AI.


  K Health''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 10.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.37
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 10.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/k-health/k-health-2026-07-25T223349.png
security:
- kind: domain-security
  name: K Health Domain Security
  slug: k-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: k-health
tags:
- Company
- Health
- Healthcare
- Telehealth
- Clinical AI
- Primary Care
- Virtual Care
- Digital Health
website: https://khealth.com/
---
