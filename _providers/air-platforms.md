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
- group: operate
  href: https://artifacts.apis.io/air-platforms/changelog/air-platforms-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/air-platforms-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.airplatforms.com/
- group: design
  href: https://artifacts.apis.io/air-platforms/conformance/air-platforms-conformance.yml
  title: ''
  type: Conformance
  url: conformance/air-platforms-conformance.yml
- group: other
  href: https://artifacts.apis.io/air-platforms/hosts/air-platforms-hosts.yml
  title: ''
  type: Hosts
  url: hosts/air-platforms-hosts.yml
- group: other
  href: https://artifacts.apis.io/air-platforms/vendors/air-platforms-vendors.yml
  title: ''
  type: Vendors
  url: vendors/air-platforms-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.airplatforms.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.airplatforms.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.airplatforms.com/use-cases/pricing-valuation
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.airplatforms.com/release-notes
- group: auth
  href: https://artifacts.apis.io/air-platforms/security/air-platforms-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/air-platforms-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/air-platforms/security/air-platforms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/air-platforms-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.airplatforms.com/
- group: commercial
  href: https://artifacts.apis.io/air-platforms/terms/air-platforms-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/air-platforms-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/air-platforms/privacy/air-platforms-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/air-platforms-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/air-platforms/eligibility/air-platforms-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/air-platforms-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/air-platforms/data-license/air-platforms-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/air-platforms-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: No OpenAPI or other machine-readable contract was found on the provider's hosts.
  evidence:
  - status: 200
    url: https://www.airplatforms.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: AIR Platforms provides AI-native credit intelligence solutions, offering real-time risk monitoring, exposure analysis, and AI-driven credit scoring for financial institutions. Their platform delivers explainable intelligence across companies, helping banks, asset managers, and hedge funds make informed credit decisions with daily scoring and rapid deployment.
image: https://www.airplatforms.com/og-image.png
layout: provider
modified: '2026-10-29'
name: AIR Platforms
nav: Providers
network: true
overview: 'AIR Platforms is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Credit, Finance, and Risk Management.


  AIR Platforms'' developer surface includes changelog, pricing, and 14 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.23
      facet: regulatory
      mean: 15.1
      score: 16.6
      weight: 0.15
    base: 19.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.31
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.3
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/air-platforms/air-platforms-2026-11-03T120515.png
security:
- kind: domain-security
  name: AIR Platforms Domain Security
  slug: air-platforms-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: AIR Platforms Trust Center
  slug: air-platforms-trust-center
  summary_line: SOC 2
slug: air-platforms
tags:
- Company
- Artificial Intelligence
- Credit
- Finance
- Risk Management
website: https://www.airplatforms.com/
---
