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
- group: operate
  href: https://artifacts.apis.io/comulate/rate-limits/comulate-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/comulate-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://comulate.com
- group: start
  title: ''
  type: Login
  url: https://app.comulate.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://comulate.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://comulate.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: mailto:support@comulate.com
- group: operate
  title: ''
  type: StatusPage
  url: https://trust.comulate.com
- group: auth
  title: ''
  type: Compliance
  url: https://comulate.com/security
- group: auth
  title: ''
  type: Security
  url: https://comulate.com/security
- group: auth
  href: https://artifacts.apis.io/comulate/security/comulate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/comulate-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/comulate/security/comulate-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/comulate-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/comulate/security/comulate-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/comulate-trust-center.yml
- group: design
  href: https://artifacts.apis.io/comulate/conformance/comulate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/comulate-conformance.yml
- group: design
  href: https://artifacts.apis.io/comulate/lifecycle/comulate-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/comulate-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/comulate/llms/comulate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/comulate-llms.txt
- group: commercial
  href: https://artifacts.apis.io/comulate/plans/comulate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/comulate-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/comulate/packages/comulate-packages.yml
  title: ''
  type: Packages
  url: packages/comulate-packages.yml
- group: commercial
  href: https://artifacts.apis.io/comulate/terms/comulate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/comulate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/comulate/privacy/comulate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/comulate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/comulate/compliance/comulate-compliance.yml
  title: ''
  type: Attestations
  url: compliance/comulate-compliance.yml
- group: other
  href: https://artifacts.apis.io/comulate/eligibility/comulate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/comulate-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/comulate/data-license/comulate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/comulate-data-license.yml
coverage:
  checked: '2026-08-14'
  detail: api.comulate.com is a live first-party Comulate API host whose root health check returns 200 but which answers HTTP 401 "Unauthorized" on every other path including /openapi.json, and Comulate publishes no developer portal at all (comulate.com/developers returns 404 and docs.comulate.com does not resolve), so the contract is reachable only by contracted broker customers.
  evidence:
  - status: 200
    url: https://api.comulate.com/
  - status: 401
    url: https://api.comulate.com/openapi.json
  - status: 404
    url: https://www.comulate.com/developers
  reason: customer-only-docs
  state: gated
created: '2026-07-17'
description: Comulate is an accounting automation and revenue intelligence platform built for large insurance brokers. It captures carrier statement data across spreadsheets, PDFs, and email, then automatically reconciles direct-bill and carrier-payables transactions against policies to eliminate manual back-office accounting work. Its Revenue Intelligence layer adds commission forecasting, variance tracking, and missing-commission detection. Comulate is delivered as a hosted application at app.comulate.com with native connectors to broker management systems including Epic, BenefitPoint, AMS360, Microsoft Dynamics, and Salesforce. The company was surfaced as a Bond Capital portfolio company and enriched in the API Evangelist network; it publishes no public developer API or documentation as of this profile.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/comulate.png
layout: provider
modified: '2026-08-14'
name: Comulate
nav: Providers
network: true
overview: 'Comulate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Accounting, and Reconciliation.


  Comulate''s developer surface includes support and 21 more developer resources.'
plans:
- name: Comulate Plans Pricing
  plan_count: 0
  slug: comulate-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Comulate Rate Limits
  slug: comulate-rate-limits
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 16.6
      score: 28.0
      weight: 0.15
    base: 22.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.71
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 23.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/comulate/comulate-2026-07-25T210210.png
security:
- kind: domain-security
  name: Comulate Domain Security
  slug: comulate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Comulate Vulnerability Disclosure
  slug: comulate-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Comulate Trust Center
  slug: comulate-trust-center
  summary_line: SOC 2 Type II, SOC 1 Type II
slug: comulate
tags:
- Company
- Insurance
- Insurtech
- Accounting
- Reconciliation
- Automation
- Revenue Intelligence
- Fintech
- Insurance Brokers
website: https://comulate.com
---
