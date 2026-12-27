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
- group: auth
  href: https://artifacts.apis.io/nilus/security/nilus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nilus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nilus.com/
- group: company
  title: ''
  type: Blog
  url: https://www.nilus.com/blog/
- group: start
  title: ''
  type: SignUp
  url: https://www.nilus.com/get-started
- group: start
  title: ''
  type: Login
  url: https://app.nilus.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nilus.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nilus.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.nilus.com/
- group: design
  href: https://artifacts.apis.io/nilus/conformance/nilus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nilus-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/nilus/terms/nilus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nilus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nilus/privacy/nilus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nilus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nilus/compliance/nilus-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nilus-compliance.yml
- group: other
  href: https://artifacts.apis.io/nilus/eligibility/nilus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nilus-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nilus/ai-preferences/nilus-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nilus-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nilus/data-license/nilus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nilus-data-license.yml
created: '2026-07-17'
description: Nilus is an AI-powered treasury management platform ("your agentic workforce for treasury") that gives finance teams real-time cash visibility across banks, entities and currencies. Its modular platform pairs pre-built AI agents with connectivity to 20,000+ banks and payment service providers (via SWIFT, host-to-host and API) and major ERPs (SAP, Oracle, NetSuite, Dynamics 365) to automate reconciliation, cash-flow forecasting, payment workflows, FX exposure tracking, debt-covenant monitoring and idle-cash investment. Founded in 2021 by Daniel Kalish (ex-PayPal) and Danielle Shaul (ex-Fundbox), Nilus is based in New York with a Tel Aviv presence, is backed by Bessemer Venture Partners, Felicis and Vesey Ventures, and serves customers including Alloy, Taboola, Made In Cookware and Planned Parenthood. Nilus operates as a closed B2B SaaS and does not currently publish a public developer API, OpenAPI contract or developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nilus.png
layout: provider
modified: '2026-07-20'
name: Nilus
nav: Providers
network: true
overview: 'Nilus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Treasury, Cash Management, and Payments.


  Nilus'' developer surface includes engineering blog, signup flow, and 13 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 19.5
      score: 17.1
      weight: 0.15
    base: 18.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.46
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nilus/nilus-2026-08-07T185302.png
security:
- kind: domain-security
  name: Nilus Domain Security
  slug: nilus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nilus
tags:
- Company
- Fintech
- Treasury
- Cash Management
- Payments
- Reconciliation
- Financial Operations
- Artificial Intelligence
website: https://www.nilus.com/
---
