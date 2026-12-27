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
- description: MCP (Microservice Control Protocol) server for Duck Tax providing API access.
  name: Duck Tax MCP
  slug: duck-tax-mcp
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/ducktax-com/security/ducktax-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ducktax-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/ducktax-com/conformance/ducktax-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ducktax-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ducktax-com/llms/ducktax-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ducktax-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/ducktax-com/well-known/ducktax-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ducktax-com-security.txt
- group: agent
  href: https://artifacts.apis.io/ducktax-com/well-known/ducktax-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ducktax-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ducktax-com/hosts/ducktax-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ducktax-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ducktax-com/vendors/ducktax-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ducktax-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ducktax-com/security/ducktax-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ducktax-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ducktax-com/security/ducktax-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ducktax-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ducktax.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ducktax.com/docs/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://ducktax.com/docs/mcp
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ducktax.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ducktax.com/tos
- group: commercial
  title: ''
  type: Pricing
  url: https://ducktax.com/
coverage:
  checked: '2026-11-06'
  detail: MCP documentation is served as a JavaScript-rendered HTML page with no machine-readable spec.
  evidence:
  - status: 200
    url: https://ducktax.com/docs/mcp
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-06'
description: Duck Tax provides a free online checker for UK micro-entity company accounts. Users can input their financial figures to generate an FRS 105 balance sheet, identify errors, and ensure compliance before filing. The service is offered by Spark Games Ltd and aims to simplify small business accounting with a zero‑cost tool.
image: https://ducktax.com/opengraph-image?48421b6213f07c99
layout: provider
modified: '2026-11-06'
name: Duck Tax
nav: Providers
network: true
overview: 'Duck Tax is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Accounting, United Kingdom, and Micro-entity.


  Duck Tax''s developer surface includes documentation, API reference, pricing, and 12 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 18.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.93
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Duck Tax Domain Security
  slug: ducktax-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Duck Tax Vulnerability Disclosure
  slug: ducktax-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ducktax-com
tags:
- Finance
- Accounting
- United Kingdom
- Micro-entity
website: https://ducktax.com/
---
