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
- description: Finexio provides AP Payments as a Service with virtual cards, ACH, and supplier management.
  name: Finexio API
  slug: finexio-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/finexio/vendors/finexio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/finexio-vendors.yml
- group: operate
  href: https://artifacts.apis.io/finexio/changelog/finexio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/finexio-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.finexio.com/security
- group: design
  href: https://artifacts.apis.io/finexio/conformance/finexio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finexio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/finexio/llms/finexio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finexio-llms.txt
- group: auth
  href: https://artifacts.apis.io/finexio/well-known/finexio-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/finexio-security.txt
- group: agent
  href: https://artifacts.apis.io/finexio/well-known/finexio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/finexio-well-known.yml
- group: other
  href: https://artifacts.apis.io/finexio/hosts/finexio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/finexio-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.finexio.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.finexio.com/en-us/s/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.finexio.com/status
- group: auth
  title: ''
  type: Security
  url: https://www.finexio.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.finexio.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.finexio.com/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.finexio.com/release-notes
- group: company
  title: ''
  type: Blog
  url: https://www.finexio.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://finexio.readme.io/reference
- group: docs
  title: ''
  type: Documentation
  url: https://developer.finexio.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.finexio-stage.com/v2/counterparties/&quot;
- group: auth
  href: https://artifacts.apis.io/finexio/security/finexio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/finexio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/finexio/security/finexio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/finexio-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/finexio/security/finexio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finexio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.finexio.com
coverage:
  checked: '2026-12-01'
  detail: API endpoints require authentication and return 421 IP whitelist errors.
  evidence:
  - status: 421
    url: https://api.finexio.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-12-01'
description: Finexio provides AP Payments as a Service, offering virtual cards, ACH, and supplier management solutions. The platform enables businesses to automate payment operations, improve cash flow, and gain analytics on spend. Finexio serves enterprises across various industries, focusing on secure, scalable payment infrastructure and fraud prevention.
image: https://www.finexio.com/opengraph-image
layout: provider
modified: '2026-12-01'
name: Finexio
nav: Providers
network: true
overview: 'Finexio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, AP, Virtual Cards, and Fintech.


  Finexio''s developer surface includes changelog, support, engineering blog, API reference, documentation, and 18 more developer resources.'
plans:
- name: Finexio Plans Pricing
  plan_count: 0
  slug: finexio-plans-pricing
random_paper: 34
score:
  band: thin
  composite: 27.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.12
      facet: regulatory
      mean: 19.5
      score: 33.6
      weight: 0.15
    base: 25.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.74
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 19.8
    discoverability: 85.7
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 33.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Finexio Domain Security
  slug: finexio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Finexio Vulnerability Disclosure
  slug: finexio-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Finexio Trust Center
  slug: finexio-trust-center
  summary_line: SOC 2
slug: finexio
tags:
- Company
- Payments
- AP
- Virtual Cards
- Fintech
website: https://www.finexio.com
---
