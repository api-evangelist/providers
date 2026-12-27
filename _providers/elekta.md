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
- group: auth
  title: ''
  type: Compliance
  url: https://www.elekta.com/company/digital-product-security/
- group: auth
  href: https://artifacts.apis.io/elekta/security/elekta-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/elekta-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/elekta/well-known/elekta-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/elekta-well-known.yml
- group: other
  href: https://artifacts.apis.io/elekta/hosts/elekta-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elekta-hosts.yml
- group: other
  href: https://artifacts.apis.io/elekta/vendors/elekta-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elekta-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.elekta.com/legal-notices/
- group: operate
  title: ''
  type: Support
  url: https://www.elekta.com/tags/support/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Elekta
- group: auth
  href: https://artifacts.apis.io/elekta/security/elekta-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/elekta-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/elekta/security/elekta-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/elekta-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/elekta/security/elekta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elekta-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.elekta.com/
- group: commercial
  href: https://artifacts.apis.io/elekta/terms/elekta-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/elekta-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/elekta/eligibility/elekta-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/elekta-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/elekta/data-license/elekta-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/elekta-data-license.yml
coverage:
  checked: '2026-10-12'
  detail: Elekta's website provides no developer program or API documentation.
  evidence:
  - status: 200
    url: https://www.elekta.com/
  reason: no-developer-program
  state: none
created: '2026-10-12'
description: Elekta provides radiation oncology and cancer care solutions, offering advanced radiotherapy equipment, software, and services. The company focuses on innovative treatments such as MR-Linac, adaptive radiotherapy, and oncology informatics, serving healthcare providers worldwide.
image: https://www.elekta.com/og-default-1200-630_hu_a405b2b0c8001544.jpg
layout: provider
modified: '2026-10-12'
name: Elekta
nav: Providers
network: true
overview: 'Elekta is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Oncology, Medical Devices, and Radiotherapy.


  Elekta''s developer surface includes support and 14 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 12.1
      score: 23.7
      weight: 0.15
    base: 13.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.32
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/elekta/elekta-2026-11-03T131406.png
security:
- kind: domain-security
  name: Elekta Domain Security
  slug: elekta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Elekta Vulnerability Disclosure
  slug: elekta-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Elekta Trust Center
  slug: elekta-trust-center
  summary_line: HIPAA, GDPR
slug: elekta
tags:
- Company
- Healthcare
- Oncology
- Medical Devices
- Radiotherapy
website: https://www.elekta.com/
---
