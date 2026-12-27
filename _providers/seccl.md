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
- description: API Overview page for Seccl developers
  name: Seccl API
  slug: seccl-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/seccl/security/seccl-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/seccl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/seccl/well-known/seccl-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/seccl-security.txt
- group: agent
  href: https://artifacts.apis.io/seccl/well-known/seccl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/seccl-well-known.yml
- group: other
  href: https://artifacts.apis.io/seccl/hosts/seccl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seccl-hosts.yml
- group: other
  href: https://artifacts.apis.io/seccl/vendors/seccl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seccl-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.seccl.tech/hc/en-gb
- group: auth
  href: https://artifacts.apis.io/seccl/security/seccl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/seccl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/seccl/security/seccl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seccl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seccl.tech
- group: start
  title: ''
  type: DeveloperPortal
  url: https://seccl.tech/developers
- group: docs
  title: ''
  type: Documentation
  url: https://seccl.tech/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://seccl.tech/about
- group: company
  title: ''
  type: Blog
  url: https://seccl.tech/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://seccl.tech/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seccl.tech/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seccl.tech/privacy
- group: commercial
  href: https://artifacts.apis.io/seccl/terms/seccl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/seccl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/seccl/privacy/seccl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/seccl-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/seccl/eligibility/seccl-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/seccl-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/seccl/data-license/seccl-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/seccl-data-license.yml
coverage:
  checked: '2026-10-13'
  detail: Developer portal provides HTML docs but no OpenAPI or other machine-readable contract.
  evidence:
  - status: 0
    url: https://api.seccl.tech/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-13'
description: Seccl provides an embedded investment platform offering services such as client onboarding, portfolio management, digital pensions, custody, and payments. Their technology enables financial advisers, neobanks, and fintechs to deliver a fully digital client experience with low-cost, scalable solutions. The platform emphasizes data control, integration flexibility, and comprehensive reporting, positioning Seccl as a modern fintech infrastructure provider.
image: https://seccl.tech/assets/images/Seccl-OG.jpg
layout: provider
modified: '2026-10-13'
name: Seccl
nav: Providers
network: true
overview: 'Seccl is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Investment Platform, Embedded Banking, and B2B.


  Seccl''s developer surface includes support, documentation, getting-started guide, engineering blog, pricing, and 15 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 20.4
      score: 17.7
      weight: 0.15
    base: 22.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.82
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 58.9
    operational_transparency: 9.5
  previous_composite: 21.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/seccl/seccl-2026-11-03T142927.png
security:
- kind: domain-security
  name: Seccl Domain Security
  slug: seccl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Seccl Vulnerability Disclosure
  slug: seccl-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: seccl
tags:
- Fintech
- Investment Platform
- Embedded Banking
- B2B
website: https://seccl.tech
---
