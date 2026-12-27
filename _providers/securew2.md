---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for Managed Service Providers to automate the lifecycle of their child organizations under an MSP tenant. Bearer-token authenticated; supports listing, retrieving, creating, and updating orga
  name: SecureW2 REST API (MSP Organization Provisioning)
  slug: securew2-rest-api-msp-organization-provisioning
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://securew2.com/feed
- group: company
  title: ''
  type: Website
  url: https://www.securew2.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://securew2.com/documentation
- group: docs
  title: ''
  type: Documentation
  url: https://securew2.com/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://securew2.com/documentation/rest-api-based-organization-provisioning-for-msps
- group: operate
  title: ''
  type: Support
  url: https://securew2.com/support
- group: company
  title: ''
  type: Blog
  url: https://securew2.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://securew2.com/pricing
- group: start
  title: ''
  type: Login
  url: https://cloud.securew2.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://securew2.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://securew2.com/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://securew2.com/integrations
- group: operate
  title: ''
  type: StatusPage
  url: https://status.securew2.com/
- group: auth
  href: https://artifacts.apis.io/securew2/authentication/securew2-authentication.yml
  title: ''
  type: Authentication
  url: authentication/securew2-authentication.yml
- group: design
  href: https://artifacts.apis.io/securew2/lifecycle/securew2-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/securew2-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/securew2/conventions/securew2-conventions.yml
  title: ''
  type: Conventions
  url: conventions/securew2-conventions.yml
- group: auth
  href: https://artifacts.apis.io/securew2/security/securew2-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/securew2-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/securew2/terms/securew2-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/securew2-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/securew2/privacy/securew2-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/securew2-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/securew2/eligibility/securew2-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/securew2-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/securew2/data-license/securew2-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/securew2-data-license.yml
created: '2026-07-17'
description: SecureW2 is a cloud-native, certificate-based network security platform whose JoinNow suite delivers passwordless authentication through Dynamic PKI, managed device onboarding, and a multi-tenant Cloud RADIUS service for 802.1X Wi-Fi and wired access. Its public REST API lets Managed Service Providers programmatically provision and manage child organizations, and its certificate-issuance APIs automate EAP-TLS enrollment across MDM, IdP, and RMM integrations. SecureW2 is backed by Insight Partners and focuses on continuous, identity- and risk-aware trust for both human and non-human identities.
image: https://www.securew2.com/wp-content/uploads/2021/09/securew2-logo.png
layout: provider
modified: '2026-10-06'
name: SecureW2
nav: Providers
network: true
overview: 'SecureW2 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Authentication, PKI, and Certificates.


  SecureW2''s developer surface includes documentation, API reference, support, engineering blog, pricing, authentication, and 15 more developer resources.'
random_paper: 16
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 27.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.81
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 27.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/securew2/securew2-2026-09-02T154722.png
security:
- kind: authentication
  name: SecureW2 Authentication
  slug: securew2-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SecureW2 Domain Security
  slug: securew2-domain-security
  summary_line: TLSv1.3 · DMARC
slug: securew2
tags:
- Company
- Cybersecurity
- Authentication
- PKI
- Certificates
- Network Security
- Passwordless
- RADIUS
- Identity
- MSP
website: https://www.securew2.com/
---
