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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/deeploi/security/deeploi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/deeploi-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/deeploi/security/deeploi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deeploi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.deeploi.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.deeploi.io/en/docs/platform/get-started
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.deeploi.io
- group: commercial
  title: ''
  type: Pricing
  url: https://www.deeploi.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.deeploi.io/magazine
- group: start
  title: ''
  type: Login
  url: https://app.deeploi.io/dashboard
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.deeploi.io/legal/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.deeploi.io/legal/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.deeploi.io/legal/security
- group: design
  href: https://artifacts.apis.io/deeploi/conformance/deeploi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deeploi-conformance.yml
- group: other
  href: https://artifacts.apis.io/deeploi/privacy/deeploi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/deeploi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/deeploi/compliance/deeploi-compliance.yml
  title: ''
  type: Attestations
  url: compliance/deeploi-compliance.yml
created: '2026-07-17'
description: Deeploi (deeploi GmbH) is a Berlin-based all-in-one IT management (ITSM) platform for mid-sized businesses and startups, primarily across the DACH region. It centralizes employee onboarding and offboarding, device and inventory management, software and license/account administration, cybersecurity and compliance policies, and unlimited expert IT support in a single dashboard priced per active employee. Deeploi operates an Information Security Management System aligned with ISO/IEC 27001 and is GDPR compliant, publishing its posture through a Kertos-powered Trust Center. The company is backed by Atomico. Deeploi does not currently publish a public developer API; this profile captures its identity, security posture, and public web properties.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/deeploi.png
layout: provider
modified: '2026-07-18'
name: Deeploi
nav: Providers
network: true
overview: 'Deeploi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, IT Management, ITSM, and Device Management.


  Deeploi''s developer surface includes documentation, pricing, engineering blog, and 11 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 18.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.5
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 19.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/deeploi/deeploi-2026-07-25T211554.png
security:
- kind: domain-security
  name: Deeploi Domain Security
  slug: deeploi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Deeploi Trust Center
  slug: deeploi-trust-center
  summary_line: GDPR, ISO 27001 (ISMS aligned)
slug: deeploi
tags:
- Company
- Software-as-a-Service
- IT Management
- ITSM
- Device Management
- Employee Onboarding
- Cybersecurity
- Compliance
- DACH
- MDM
website: https://www.deeploi.io
---
