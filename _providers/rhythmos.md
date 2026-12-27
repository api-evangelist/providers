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
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://rhythmos.io
- group: company
  title: ''
  type: Blog
  url: https://rhythmos.io/blog/
- group: operate
  title: ''
  type: Support
  url: https://rhythmos.io/contact-us/
- group: start
  title: ''
  type: SignUp
  url: https://rhythmos.io/get-started/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rhythmos.io/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rhythmos.io/terms-and-conditions/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rhythmosio/
- group: auth
  title: ''
  type: Compliance
  url: https://rhythmos.io/security-compliance/
- group: auth
  href: https://artifacts.apis.io/rhythmos/security/rhythmos-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rhythmos-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://rhythmos.io/security-compliance/
- group: auth
  href: https://artifacts.apis.io/rhythmos/security/rhythmos-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rhythmos-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rhythmos/security/rhythmos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rhythmos-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/rhythmos/terms/rhythmos-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rhythmos-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rhythmos/privacy/rhythmos-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rhythmos-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rhythmos/compliance/rhythmos-compliance.yml
  title: ''
  type: Attestations
  url: compliance/rhythmos-compliance.yml
- group: other
  href: https://artifacts.apis.io/rhythmos/eligibility/rhythmos-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rhythmos-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/rhythmos/data-license/rhythmos-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rhythmos-data-license.yml
created: '2026-07-17'
description: Rhythmos (rhythmos.io) provides modern analytics for managing electric-vehicle charging and grid infrastructure. Its platform coordinates fleet charging needs against utility and wholesale market conditions to lower energy costs and defer costly grid infrastructure investment, serving EV fleet owners, utilities, municipalities, and market aggregators through Fleet, Grid, and Market applications. Rhythmos maintains a SOC 2 Type II report and is GDPR compliant. The company is now part of Electron (electron.net). No public developer API, SDK, or developer portal is published at this time; this profile captures the company's identity, website properties, and security/compliance posture.
image: https://rhythmos.io/wp-content/uploads/2023/01/rhythmos-logo.png
layout: provider
modified: '2026-07-21'
name: Rhythmos
nav: Providers
network: true
overview: 'Rhythmos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Electric Vehicles, EV Charging, and Grid.


  Rhythmos'' developer surface includes engineering blog, support, signup flow, and 14 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 13.2
      score: 21.4
      weight: 0.15
    base: 18.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.17
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 20.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rhythmos/rhythmos-2026-09-02T153808.png
security:
- kind: domain-security
  name: Rhythmos Domain Security
  slug: rhythmos-domain-security
  summary_line: TLSv1.3 · DNSSEC
- kind: vulnerability-disclosure
  name: Rhythmos Vulnerability Disclosure
  slug: rhythmos-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Rhythmos Trust Center
  slug: rhythmos-trust-center
  summary_line: SOC 2, GDPR
slug: rhythmos
tags:
- Company
- Energy
- Electric Vehicles
- EV Charging
- Grid
- Utilities
- Analytics
- Sustainability
- Clean Energy
website: https://rhythmos.io
---
