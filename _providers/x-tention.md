---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://x-tention.com/en
- group: other
  title: ''
  type: Products
  url: https://x-tention.com/en/products
- group: company
  title: ''
  type: Blog
  url: https://x-tention.com/en/newsroom
- group: company
  title: ''
  type: BlogRSS
  url: https://x-tention.com/en/rss.xml
- group: operate
  title: ''
  type: Support
  url: https://x-tention.com/en/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://x-tention.com/en/tcs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://x-tention.com/en/privacy-policy
- group: other
  title: ''
  type: Imprint
  url: https://x-tention.com/en/imprint
- group: other
  title: ''
  type: Customers
  url: https://x-tention.com/en/success-stories
- group: learn
  title: ''
  type: Training
  url: https://mach.health/academy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/x-tention
- group: auth
  title: ''
  type: Security
  url: https://x-tention.com/en/responsible-disclosure
- group: auth
  title: ''
  type: Compliance
  url: https://x-tention.com/en/information-security-policy-clients
- group: auth
  href: https://artifacts.apis.io/x-tention/security/x-tention-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/x-tention-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/x-tention/security/x-tention-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/x-tention-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/x-tention/security/x-tention-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/x-tention-domain-security.yml
- group: design
  href: https://artifacts.apis.io/x-tention/conformance/x-tention-conformance.yml
  title: ''
  type: Conformance
  url: conformance/x-tention-conformance.yml
- group: build
  href: https://artifacts.apis.io/x-tention/packages/x-tention-packages.yml
  title: ''
  type: Packages
  url: packages/x-tention-packages.yml
- group: commercial
  href: https://artifacts.apis.io/x-tention/plans/x-tention-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/x-tention-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/x-tention/rate-limits/x-tention-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/x-tention-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/x-tention/lifecycle/x-tention-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/x-tention-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/x-tention/llms/x-tention-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/x-tention-llms.txt
- group: other
  href: https://artifacts.apis.io/x-tention/privacy/x-tention-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/x-tention-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/x-tention/compliance/x-tention-compliance.yml
  title: ''
  type: Attestations
  url: compliance/x-tention-compliance.yml
- group: other
  href: https://artifacts.apis.io/x-tention/eligibility/x-tention-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/x-tention-eligibility.yml
coverage:
  checked: '2026-09-02'
  detail: x-tention's only technical documentation lives inside the MACH Portal at portal.mach.health, an Angular application that returns the same 62,604-byte "Loading MACH Portal" login shell for every path including ones that cannot exist, so an anonymous visitor reaches no reference, no spec and no endpoint list — the public site markets HL7 v2, FHIR, openEHR, IHE and DICOM support across MACH and the Interoperability Platform but publishes no contract for any of it.
  evidence:
  - status: 200
    url: https://portal.mach.health/
  - status: 200
    url: https://portal.mach.health/.apievangelist-control-probe-does-not-exist-9f2a
  - status: 404
    url: https://x-tention.com/openapi.json
  - status: 404
    url: https://mach.health/openapi.json
  - status: 404
    url: https://x-tention.com/llms.txt
  reason: customer-only-docs
  state: gated
created: '2026-09-02'
description: 'x-tention Informationstechnologie GmbH is an Austrian healthcare IT company headquartered in Wels, Upper Austria, that builds, integrates and operates information systems for hospitals, health insurers and social-care providers across Austria, Germany, Switzerland and the United Kingdom. Its products centre on healthcare interoperability: MACH (Medical Application Connection Hub), a hybrid on-premises and cloud integration platform built on the Orchestra health service bus it acquired with soffico GmbH, together with MACH Orchestra, MACH Portal, MACH Gateway, MACH MPI, DICOM Routing, a File Streaming Channel and HL7 FHIR Templates; an Interoperability Platform covering HL7 v2, IHE, FHIR and openEHR; a Clinical Data Platform for the DACH region; a gematik-approved TI-Messenger built with Famedly on the Matrix protocol; and cybersecurity services. x-tention publishes no public developer portal, API reference or machine-readable API contract: technical documentation lives inside
  the customer-authenticated MACH Portal, so its integration surfaces are described in marketing and product literature only.'
image: https://x-tention.com/themes/custom/xttheme/logo.svg
layout: provider
modified: '2026-09-02'
name: x-tention
nav: Providers
network: true
overview: 'x-tention is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health IT, Interoperability, and Integration.


  x-tention''s developer surface includes engineering blog, support, training material, and 22 more developer resources.'
plans:
- name: x-tention Plans Pricing
  plan_count: 0
  slug: x-tention-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: x-tention Rate Limits
  slug: x-tention-rate-limits
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 12.1
      score: 30.1
      weight: 0.15
    base: 17.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.42
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - austria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 20.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 30.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/x-tention/x-tention-2026-10-11T195240.png
security:
- kind: domain-security
  name: x-tention Domain Security
  slug: x-tention-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: x-tention Vulnerability Disclosure
  slug: x-tention-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: x-tention Trust Center
  slug: x-tention-trust-center
  summary_line: ISO/IEC 27001, ISO/IEC 27701, ISO 9001
slug: x-tention
tags:
- Company
- Healthcare
- Health IT
- Interoperability
- Integration
- HL7
- FHIR
- openEHR
- DICOM
- IHE
- Hospital Information Systems
- Clinical Data
- Austria
- Cybersecurity
- Secure Messaging
website: https://x-tention.com/en
---
