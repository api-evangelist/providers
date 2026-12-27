---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://theclinician.com/
- group: company
  title: ''
  type: Blog
  url: https://theclinician.com/#insights
- group: operate
  title: ''
  type: Support
  url: https://theclinician.com/#contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/theclinician
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://theclinician.com/#/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://theclinician.com/#/terms-of-use
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/12125971
- group: auth
  title: ''
  type: Security
  url: https://theclinician.com/security/vulnerability-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/the-clinician/well-known/the-clinician-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/the-clinician-security.txt
- group: agent
  href: https://artifacts.apis.io/the-clinician/well-known/the-clinician-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/the-clinician-well-known.yml
- group: auth
  href: https://artifacts.apis.io/the-clinician/security/the-clinician-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/the-clinician-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/the-clinician/security/the-clinician-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-clinician-domain-security.yml
- group: design
  href: https://artifacts.apis.io/the-clinician/conformance/the-clinician-conformance.yml
  title: ''
  type: Conformance
  url: conformance/the-clinician-conformance.yml
- group: auth
  href: https://artifacts.apis.io/the-clinician/conformance/the-clinician-conformance.yml
  title: ''
  type: Compliance
  url: conformance/the-clinician-conformance.yml
- group: auth
  href: https://artifacts.apis.io/the-clinician/authentication/the-clinician-authentication.yml
  title: ''
  type: Authentication
  url: authentication/the-clinician-authentication.yml
- group: build
  href: https://artifacts.apis.io/the-clinician/packages/the-clinician-packages.yml
  title: ''
  type: Packages
  url: packages/the-clinician-packages.yml
- group: agent
  href: https://artifacts.apis.io/the-clinician/llms/the-clinician-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-clinician-llms.txt
- group: commercial
  href: https://artifacts.apis.io/the-clinician/plans/the-clinician-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/the-clinician-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/the-clinician/rate-limits/the-clinician-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/the-clinician-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/the-clinician/terms/the-clinician-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/the-clinician-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/the-clinician/privacy/the-clinician-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/the-clinician-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/the-clinician/eligibility/the-clinician-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/the-clinician-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/the-clinician/data-license/the-clinician-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/the-clinician-data-license.yml
coverage:
  checked: '2026-09-02'
  detail: The Clinician markets an "API-driven architecture" and an "OMOP Clinical Events API" on theclinician.com but serves no developer portal, no API reference and no contract of any kind — /docs, /developers, /api, /developer, /openapi.json, /swagger.json and /api-docs all return 404, the sitemap lists only the homepage, five /insights articles and the disclosure policy, and every integration call to action is "Book a demo" or "Request the security pack".
  evidence:
  - status: 404
    url: https://theclinician.com/developers
  - status: 404
    url: https://theclinician.com/openapi.json
  - status: 200
    url: https://theclinician.com/sitemap.xml
  - status: 200
    url: https://theclinician.com/.well-known/security.txt
  reason: sales-gate
  state: gated
created: '2026-09-02'
description: The Clinician is a New Zealand-headquartered digital health company whose product, The Clinician Platform (TCP, formerly ZEDOC), is an outcomes-intelligence layer for value-based healthcare. TCP captures patient-reported outcome and experience measures (PROMs, PREMs, CROMs) omnichannel over SMS, email, web and native mobile in 20+ languages, scores and benchmarks them automatically against MCID thresholds, runs configurable digital care pathways with a threshold-triggered alert engine, and returns outcomes to the EMR via FHIR. It sits alongside an EMR/PAS rather than replacing it, and the company markets an API-driven architecture aligned with HL7 FHIR (incl. SMART-on-FHIR), HL7 v2.x, openEHR and DICOM, plus an OMOP Clinical Events API. No public API reference, developer portal or machine-readable contract is published — API access runs through an enterprise sales engagement.
image: https://theclinician.com/og-image.png
layout: provider
modified: '2026-09-02'
name: The Clinician
nav: Providers
network: true
overview: 'The Clinician is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health IT, Patient Reported Outcomes, and PROMs.


  The Clinician''s developer surface includes engineering blog, support, authentication, and 20 more developer resources.'
plans:
- name: The Clinician Plans Pricing
  plan_count: 0
  slug: the-clinician-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: The Clinician Rate Limits
  slug: the-clinician-rate-limits
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.18
      facet: regulatory
      mean: 12.1
      score: 26.6
      weight: 0.15
    base: 17.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.6
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 15.1
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - new-zealand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 19.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/the-clinician/the-clinician-2026-10-11T130830.png
security:
- kind: authentication
  name: The Clinician Authentication
  slug: the-clinician-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: The Clinician Domain Security
  slug: the-clinician-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: The Clinician Vulnerability Disclosure
  slug: the-clinician-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: the-clinician
tags:
- Company
- Healthcare
- Health IT
- Patient Reported Outcomes
- PROMs
- Value-Based Care
- Clinical Data
- Interoperability
- FHIR
- openEHR
- Digital Health
- New Zealand
website: https://theclinician.com/
---
