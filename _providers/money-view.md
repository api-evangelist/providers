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
- group: company
  title: ''
  type: Website
  url: https://www.moneyview.in
- group: company
  title: ''
  type: Blog
  url: https://moneyview.in/blog
- group: operate
  title: ''
  type: Support
  url: https://www.moneyview.in/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.moneyview.in/privacy-policy-loans
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.moneyview.in/terms-and-conditions
- group: auth
  title: ''
  type: Security
  url: https://www.moneyview.in/security-money-view-app
- group: auth
  href: https://artifacts.apis.io/money-view/security/money-view-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/money-view-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.moneyview.in/security-money-view-app
- group: design
  href: https://artifacts.apis.io/money-view/conformance/money-view-conformance.yml
  title: ''
  type: Conformance
  url: conformance/money-view-conformance.yml
- group: auth
  href: https://artifacts.apis.io/money-view/security/money-view-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/money-view-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/money-view/llms/money-view-llms.txt
  title: Moneyview llms.txt
  type: LLMsTxt
  url: llms/money-view-llms.txt
- group: commercial
  href: https://artifacts.apis.io/money-view/terms/money-view-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/money-view-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/money-view/privacy/money-view-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/money-view-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/money-view/compliance/money-view-compliance.yml
  title: ''
  type: Attestations
  url: compliance/money-view-compliance.yml
- group: other
  href: https://artifacts.apis.io/money-view/eligibility/money-view-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/money-view-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/money-view/ai-preferences/money-view-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/money-view-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/money-view/data-license/money-view-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/money-view-data-license.yml
created: '2026-07-17'
description: Moneyview is an Indian consumer fintech platform offering a suite of financial services including personal loans (up to Rs 10L), home loans, business loans, loans against property, credit cards, fixed deposits, digital gold, motor insurance, credit tracking, and UPI payments. The platform reports serving over 12 crore users across 18,400+ pincodes. Moneyview publishes ISO 27001:2022 and PCI DSS certifications and a responsible vulnerability disclosure program, but exposes no public developer API, developer portal, or OpenAPI surface. This profile was surfaced as a portfolio company of Accel and enriched by the API Evangelist pipeline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/money-view.png
layout: provider
modified: '2026-08-08'
name: Money View
nav: Providers
network: true
overview: 'Money View is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Fintech, Lending, and Personal Loans.


  Money View''s developer surface includes engineering blog, support, and 15 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.86
      facet: regulatory
      mean: 16.6
      score: 29.0
      weight: 0.15
    base: 18.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.74
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 20.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/money-view/money-view-2026-08-07T184158.png
security:
- kind: domain-security
  name: Money View Domain Security
  slug: money-view-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Money View Vulnerability Disclosure
  slug: money-view-vulnerability-disclosure
  summary_line: contact published
slug: money-view
tags:
- Company
- Consumer
- Fintech
- Lending
- Personal Loans
- Credit
- Payments
- Insurance
- India
website: https://www.moneyview.in
---
