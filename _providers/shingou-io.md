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
- group: auth
  title: ''
  type: Security
  url: https://shingou.io/terms
- group: agent
  href: https://artifacts.apis.io/shingou-io/llms/shingou-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shingou-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/shingou-io/well-known/shingou-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shingou-io-security.txt
- group: agent
  href: https://artifacts.apis.io/shingou-io/well-known/shingou-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shingou-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/shingou-io/hosts/shingou-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shingou-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/shingou-io/vendors/shingou-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shingou-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/shingou-io/security/shingou-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/shingou-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/shingou-io/security/shingou-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shingou-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shingou.io/
- group: docs
  title: ''
  type: Documentation
  url: https://shingou.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://shingou.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://shingou.io/docs
- group: operate
  title: ''
  type: Support
  url: https://shingou.io/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shingou.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shingou.io/privacy
- group: commercial
  href: https://artifacts.apis.io/shingou-io/terms/shingou-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shingou-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shingou-io/privacy/shingou-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shingou-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/shingou-io/eligibility/shingou-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/shingou-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/shingou-io/ai-preferences/shingou-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/shingou-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/shingou-io/data-license/shingou-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/shingou-io-data-license.yml
coverage:
  checked: '2026-10-31'
  detail: The provider's documentation at https://shingou.io/docs does not publish a machine‑readable OpenAPI/GraphQL/AsyncAPI spec and attempts to fetch common spec URLs return 404.
  evidence:
  - status: 200
    url: https://shingou.io/docs
  - status: 404
    url: https://api.shingou.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: Shingou provides a point-in-time crypto market sentiment API that delivers hourly sentiment scores for cryptocurrency symbols. The service aggregates news, applies LLM scoring, and offers a transparent, verifiable log of data. Free tier includes 1,000 requests per day, with paid plans for higher volume and additional features. The platform includes comprehensive documentation, demo, research, integrations, and status pages.
image: https://shingou.io/logo.png
layout: provider
modified: '2026-10-31'
name: shingou-io
nav: Providers
network: true
overview: 'shingou-io is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Sentiment, and Data.


  shingou-io''s developer surface includes documentation, API reference, getting-started guide, support, and 16 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 19.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.52
  coverage:
    artifact_dirs: 15
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shingou-io/shingou-io-2026-11-03T143123.png
security:
- kind: domain-security
  name: shingou-io Domain Security
  slug: shingou-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: shingou-io Vulnerability Disclosure
  slug: shingou-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: shingou-io
tags:
- Company
- Cryptocurrency
- Sentiment
- Data
website: https://shingou.io/
---
