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
api_count: 1
apis:
- description: REST API for prepaid wallet, SMS verification, number rentals, eSIMs, email OTP and residential proxies.
  name: NumberHub API
  slug: numberhub-api
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/numberhub/changelog/numberhub-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/numberhub-changelog.yml
- group: design
  href: https://artifacts.apis.io/numberhub/conformance/numberhub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/numberhub-conformance.yml
- group: agent
  href: https://artifacts.apis.io/numberhub/llms/numberhub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/numberhub-llms.txt
- group: other
  href: https://artifacts.apis.io/numberhub/hosts/numberhub-hosts.yml
  title: ''
  type: Hosts
  url: hosts/numberhub-hosts.yml
- group: other
  href: https://artifacts.apis.io/numberhub/vendors/numberhub-vendors.yml
  title: ''
  type: Vendors
  url: vendors/numberhub-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://numberhub.io/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://numberhub.io/status/
- group: auth
  title: ''
  type: Security
  url: https://numberhub.io/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://numberhub.io/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://numberhub.io/pricing/
- group: start
  title: ''
  type: Login
  url: https://numberhub.io/app/login/
- group: operate
  title: ''
  type: ChangeLog
  url: https://numberhub.io/changelog/
- group: auth
  href: https://artifacts.apis.io/numberhub/security/numberhub-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/numberhub-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/numberhub/security/numberhub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/numberhub-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://numberhub.io/
- group: docs
  title: ''
  type: Documentation
  url: https://numberhub.io/api-docs/
- group: commercial
  href: https://artifacts.apis.io/numberhub/terms/numberhub-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/numberhub-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/numberhub/privacy/numberhub-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/numberhub-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/numberhub/eligibility/numberhub-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/numberhub-eligibility.yml
created: '2026-09-28'
description: NumberHub provides a REST API for a prepaid USD wallet offering SMS verification numbers, number rentals, travel eSIM data plans, email OTP services, and residential proxy data packages. The platform enables developers to programmatically receive verification SMS and email, rent phone numbers, buy prepaid data-only travel eSIMs, and access proxy endpoints, with pricing and catalog updates reflected in real time. It supports idempotent operations via Idempotency-Key and detailed retry semantics for action endpoints.
image: https://numberhub.io/og.jpg
layout: provider
modified: '2026-09-28'
name: NumberHub
nav: Providers
network: true
overview: 'NumberHub is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Telecommunications, SMS Verification, eSIM, and Residential Proxies.


  NumberHub''s developer surface includes changelog, pricing, documentation, and 16 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.2
      facet: regulatory
      mean: 20.4
      score: 21.7
      weight: 0.15
    base: 23.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.34
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 38.1
  previous_composite: 23.3
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/numberhub/numberhub-2026-10-11T111657.png
security:
- kind: domain-security
  name: NumberHub Domain Security
  slug: numberhub-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: NumberHub Vulnerability Disclosure
  slug: numberhub-vulnerability-disclosure
  summary_line: no policy recorded
slug: numberhub
tags:
- Telecommunications
- SMS Verification
- eSIM
- Residential Proxies
website: https://numberhub.io/
---
