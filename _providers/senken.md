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
  type: Website
  url: https://senken.io
- group: company
  title: ''
  type: Blog
  url: https://senken.io/blog
- group: operate
  title: ''
  type: Support
  url: https://senken.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://senken.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://senken.io/privacy-policy
- group: auth
  href: https://artifacts.apis.io/senken/security/senken-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/senken-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/senken/terms/senken-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/senken-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/senken/privacy/senken-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/senken-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/senken/eligibility/senken-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/senken-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/senken/data-license/senken-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/senken-data-license.yml
created: '2026-07-17'
description: Senken (Senken GmbH, Berlin) is a carbon credit procurement marketplace and advisory for European enterprises. It curates high-integrity carbon credits by scoring climate projects across 600+ data points with its Sustainability Integrity Index (SII), aligned to the Oxford Offsetting Principles and ICVCM Core Carbon Principles, rejecting roughly 95% of available credits. Products span advisory (CSRD, SBTi, CDP compliance), vetted procurement, audit-ready documentation (Champion's Kit), the SBTi 2035 Reserve carbon-removal supply, an OER portfolio, and free self-serve tools at tools.senken.io (checkout, portfolio calculator, OER calculator, EU greenwashing auditor). Clients include Vodafone, Deutsche Telekom, DZ Bank, and Union Investment. No public developer API is published as of this enrichment pass.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/senken.png
layout: provider
modified: '2026-07-21'
name: Senken
nav: Providers
network: true
overview: 'Senken is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Planetary Health, Carbon Credits, Carbon Markets, and Carbon Removal.


  Senken''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.39
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.4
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
screenshot: https://apis.io/screenshots/senken/senken-2026-09-02T154845.png
security:
- kind: domain-security
  name: Senken Domain Security
  slug: senken-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: senken
tags:
- Company
- Planetary Health
- Carbon Credits
- Carbon Markets
- Carbon Removal
- Sustainability
- Climate
- ESG
website: https://senken.io
---
