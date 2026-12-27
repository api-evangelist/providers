---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Obra provides a public API documented on their website, but no machine‑readable contract (OpenAPI, GraphQL, etc.) was found.
  name: Obra API
  slug: obra-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/tryobra-com/plans/tryobra-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tryobra-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tryobra-com/changelog/tryobra-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tryobra-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/tryobra-com/security/tryobra-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/tryobra-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/tryobra-com/llms/tryobra-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tryobra-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/tryobra-com/well-known/tryobra-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tryobra-com-security.txt
- group: agent
  href: https://artifacts.apis.io/tryobra-com/well-known/tryobra-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tryobra-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tryobra-com/hosts/tryobra-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tryobra-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tryobra-com/vendors/tryobra-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tryobra-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tryobra.com/terms
- group: operate
  title: ''
  type: Support
  url: https://tryobra.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tryobra.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://tryobra.com/pricing
- group: start
  title: ''
  type: Login
  url: https://tryobra.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://tryobra.com/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://tryobra.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://tryobra.com/help/project-money-setup
- group: auth
  href: https://artifacts.apis.io/tryobra-com/security/tryobra-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tryobra-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tryobra-com/security/tryobra-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tryobra-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tryobra.com/
coverage:
  checked: '2026-11-27'
  detail: The provider's documentation pages contain no OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL files despite public guides.
  evidence:
  - status: 200
    url: https://tryobra.com/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Obra provides job costing and estimating software tailored for contractors and small construction businesses. It offers bilingual support from day one, focusing on project finance, transparent budgeting, and detailed expense tracking to help independent contractors manage their projects efficiently. The platform emphasizes ease of use, integration with common accounting tools, and compliance with industry standards, aiming to simplify financial operations for the construction sector.
image: https://tryobra.com/images/social/obra-og-dark@2x-b1f6882cd79e28734e7d6a8f15df0314.png?vsn=d
layout: provider
modified: '2026-11-27'
name: Obra
nav: Providers
network: true
overview: 'Obra is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Finance, Estimating, and Job Costing.


  Obra''s developer surface includes changelog, support, pricing, documentation, getting-started guide, and 14 more developer resources.'
plans:
- name: Obra Plans Pricing
  plan_count: 2
  slug: tryobra-com-plans-pricing
random_paper: 15
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 26.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.2
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 28.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Obra Domain Security
  slug: tryobra-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Obra Vulnerability Disclosure
  slug: tryobra-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tryobra-com
tags:
- Company
- Construction
- Finance
- Estimating
- Job Costing
website: https://tryobra.com/
---
