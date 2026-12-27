---
access_model:
  confidence: high
  label: NHS partner conformance (IM1 / GP Connect / TPP Integration Request)
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - integration-request
  - im1-pairing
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
api_count: 6
apis:
- description: TPP's local client-integration interface allowing an approved third-party application to interact with a running SystmOne client. Communication is performed with XML documents (validated against publi
  name: SystmOne Client Integration API
  slug: systmone-client-integration-api
- description: TPP's Patient Facing Services API, enabling patient-facing applications to interact with SystmOne for services such as appointment booking, prescription requests, and record access. Distributed as a d
  name: SystmOne Patient Facing Services (PFS) API
  slug: systmone-pfs-api
- description: TPP's Generic HTML API for embedding and launching third-party web content in context within the SystmOne client. Distributed as a downloadable specification package. Access requires TPP's Integration
  name: SystmOne Generic HTML API
  slug: systmone-generic-html-api
- description: TPP's Telephony API for integrating telephony systems with SystmOne, supporting computer-telephony workflows such as inbound-call patient matching. Distributed as a downloadable specification package.
  name: SystmOne Telephony API
  slug: systmone-telephony-api
- description: The NHS England national integration route by which approved third-party applications connect directly to GP clinical systems including TPP SystmOne. IM1 comprises the Transaction API (real-time read/
  name: Interface Mechanism 1 (IM1)
  slug: im1-interface-mechanism-1
- description: GP Connect is NHS England's national FHIR-based interoperability programme. TPP SystmOne clinical records are exposed through GP Connect's FHIR API for authorised record viewing, appointment managemen
  name: GP Connect (FHIR)
  slug: gp-connect
artifact_total: 8
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://tpp-uk.com/feed/
- group: auth
  href: https://artifacts.apis.io/tpp-systmone/security/tpp-systmone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tpp-systmone-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tpp-uk.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tpp-uk.com/resources/integration-request/
- group: docs
  title: ''
  type: Documentation
  url: https://tpp-uk.com/resources/integration-request/
- group: start
  title: ''
  type: GettingStarted
  url: https://digital.nhs.uk/services/digital-services-for-integrated-care/im1-pairing-integration
- group: company
  title: ''
  type: Blog
  url: https://tpp-uk.com/news-insights/
- group: operate
  title: ''
  type: Support
  url: https://tpp-uk.com/contact_us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tpp-uk.com/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://tpp-uk.com/cyber-essentials-plus/
- group: auth
  title: ''
  type: Compliance
  url: https://tpp-uk.com/iso-27001/
- group: auth
  href: https://artifacts.apis.io/tpp-systmone/authentication/tpp-systmone-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tpp-systmone-authentication.yml
- group: design
  href: https://artifacts.apis.io/tpp-systmone/conformance/tpp-systmone-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tpp-systmone-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tpp-systmone/well-known/tpp-systmone-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tpp-systmone-well-known.yml
- group: design
  href: https://artifacts.apis.io/tpp-systmone/lifecycle/tpp-systmone-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tpp-systmone-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/tpp-systmone/llms/tpp-systmone-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tpp-systmone-llms.txt
- group: other
  href: https://artifacts.apis.io/tpp-systmone/privacy/tpp-systmone-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tpp-systmone-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tpp-systmone/compliance/tpp-systmone-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tpp-systmone-compliance.yml
created: '2026-07-24'
description: TPP (The Phoenix Partnership) is a UK healthcare software company founded in 1997 and headquartered in Leeds, England. Its flagship clinical system, SystmOne, is one of the two dominant GP electronic health record platforms in England (alongside EMIS Web) and holds more than 61 million patient records shared across the NHS, serving over 300,000 users and 7,800+ organisations spanning general practice, hospitals, urgent care, mental health, community, and social care. TPP does not operate a public self-serve developer portal; integration is a gated, partner-conformance process. Third parties integrate with SystmOne through NHS England's Interface Mechanism 1 (IM1 Transaction, Bulk, and Patient Facing Services APIs) and the national GP Connect FHIR programme, both governed by the Digital Care Services (DCS) framework and a Supplier Conformance Assessment List (SCAL) approved by NHS England. TPP additionally publishes its own downloadable interface specifications - the SystmOne
  Client Integration API (XML over a TCP socket), a Patient Facing Services (PFS) API, a Generic HTML API, and a Telephony API - and a formal Integration Request process. Home market is the United Kingdom, exclusively within the NHS.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-10-06'
name: TPP (SystmOne)
nav: Providers
network: true
overview: 'TPP (SystmOne) is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, United Kingdom, Electronic Health Records, FHIR, and HL7.


  TPP (SystmOne)''s developer surface includes documentation, getting-started guide, engineering blog, support, authentication, and 13 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 12.1
      score: 18.8
      weight: 0.15
    base: 24.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.9
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 69.6
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 25.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tpp-systmone/tpp-systmone-2026-09-02T164009.png
security:
- kind: authentication
  name: TPP (SystmOne) Authentication
  slug: tpp-systmone-authentication
  summary_line: mutualTLS/nhs-jwt/approval-gated-socket · 3 schemes
- kind: domain-security
  name: TPP (SystmOne) Domain Security
  slug: tpp-systmone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tpp-systmone
tags:
- Healthcare
- United Kingdom
- Electronic Health Records
- FHIR
- HL7
- Interoperability
- GP Connect
- IM1
- National Health System
- Primary Care
- Clinical System
website: https://tpp-uk.com
---
