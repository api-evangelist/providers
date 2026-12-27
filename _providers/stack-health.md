---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://stackhealthcare.com
- group: start
  title: ''
  type: SignUp
  url: https://app.stackhealthcare.com/quote
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stackhealthcare.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stackhealthcare.com/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.stackhealthcare.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.stackhealthcare.com/
- group: auth
  href: https://artifacts.apis.io/stack-health/well-known/stack-health-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stack-health-security.txt
- group: agent
  href: https://artifacts.apis.io/stack-health/well-known/stack-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stack-health-well-known.yml
- group: auth
  href: https://artifacts.apis.io/stack-health/security/stack-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stack-health-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/stack-health/security/stack-health-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stack-health-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://app.stackhealthcare.com/.well-known/security.txt
- group: commercial
  href: https://artifacts.apis.io/stack-health/terms/stack-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stack-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stack-health/privacy/stack-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stack-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/stack-health/eligibility/stack-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/stack-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/stack-health/ai-preferences/stack-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/stack-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/stack-health/data-license/stack-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/stack-health-data-license.yml
created: '2026-07-17'
description: Stack Healthcare (stackhealthcare.com) is a health-insurance fintech offering affordable, flexible coverage for small businesses and their teams. Operating as a technology company rather than a bank, Stack acts as a HIPAA Business Associate to employer-sponsored health plans, processing Protected Health Information for enrollment and benefits administration, and partners with Stripe for payments and Celtic Bank for issuing commercial cards. The company was surfaced as a portfolio company of 8vc and added to the API Evangelist network. As of this enrichment pass Stack publishes no public API, developer portal, SDK, or documentation surface — the product is a waitlist-gated web application — so this profile captures the identity, security, and compliance posture that is publicly verifiable.
image: https://stackhealthcare.com/favicon.ico
layout: provider
modified: '2026-07-21'
name: Stack Health
nav: Providers
network: true
overview: 'Stack Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Insurance, Healthcare, Fintech, and Insurance.


  Stack Health''s developer surface includes signup flow and 15 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 16.6
      score: 22.8
      weight: 0.15
    base: 16.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.43
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 17.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stack-health/stack-health-2026-09-02T160714.png
security:
- kind: domain-security
  name: Stack Health Domain Security
  slug: stack-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Stack Health Vulnerability Disclosure
  slug: stack-health-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Stack Health Trust Center
  slug: stack-health-trust-center
  summary_line: HIPAA
slug: stack-health
tags:
- Company
- Health Insurance
- Healthcare
- Fintech
- Insurance
- Employee Benefits
- Small Business
- HIPAA
website: https://stackhealthcare.com
---
