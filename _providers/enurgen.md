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
- group: company
  title: ''
  type: Website
  url: https://enurgen.com/
- group: company
  title: ''
  type: Blog
  url: https://enurgen.com/blog/
- group: start
  title: ''
  type: Login
  url: https://app.enurgen.com/auth/login
- group: operate
  title: ''
  type: Support
  url: https://enurgen.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://enurgen.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://enurgen.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/enurgen/security/enurgen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enurgen-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/enurgen/terms/enurgen-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/enurgen-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/enurgen/privacy/enurgen-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/enurgen-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/enurgen/eligibility/enurgen-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/enurgen-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/enurgen/data-license/enurgen-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/enurgen-data-license.yml
created: '2026-07-17'
description: Enurgen is a solar energy software company whose DUET platform uses 3D physics-based modeling to optimize photovoltaic assets across their entire lifecycle. The platform spans three products - Design, Construction, and Operations - helping large-scale solar developers, independent power producers, EPC engineers, and asset managers improve energy yield estimates, validate construction against expected performance, and monitor plants in production to close the gap between forecasted (P50) and actual field output. Enurgen is a Techstars-backed company; customers include Scatec, Potentia, Lightsource, Eni, and Kiewit. The company operates a customer web application at app.enurgen.com but does not currently publish a public developer API, documentation, or SDKs. This API Evangelist profile is an enrichment pass that captures the company's public web properties and domain security posture.
image: https://enurgen.com/wp-content/uploads/2025/10/logo.png
layout: provider
modified: '2026-07-19'
name: Enurgen
nav: Providers
network: true
overview: 'Enurgen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Solar Energy, Renewable Energy, Energy, and Asset Management.


  Enurgen''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.54
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/enurgen/enurgen-2026-07-25T213439.png
security:
- kind: domain-security
  name: Enurgen Domain Security
  slug: enurgen-domain-security
  summary_line: TLSv1.3 · DMARC
slug: enurgen
tags:
- Company
- Solar Energy
- Renewable Energy
- Energy
- Asset Management
- Software
- Software-as-a-Service
- Analytics
- Energy Optimization
website: https://enurgen.com/
---
