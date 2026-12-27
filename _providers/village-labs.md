---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/village-labs/security/village-labs-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/village-labs-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/village-labs/conformance/village-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/village-labs-conformance.yml
- group: auth
  href: https://artifacts.apis.io/village-labs/well-known/village-labs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/village-labs-security.txt
- group: agent
  href: https://artifacts.apis.io/village-labs/well-known/village-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/village-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/village-labs/hosts/village-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/village-labs-hosts.yml
- group: build
  href: https://artifacts.apis.io/village-labs/integrations/village-labs-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/village-labs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/village-labs/vendors/village-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/village-labs-vendors.yml
- group: auth
  href: https://artifacts.apis.io/village-labs/security/village-labs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/village-labs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/village-labs/security/village-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/village-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.villagelabs.com/
- group: company
  title: ''
  type: Blog
  url: https://www.villagelabs.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.villagelabs.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.villagelabs.com/terms-of-service
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/villagelabs/
coverage:
  checked: '2026-12-24'
  detail: Village Labs sells the Peninsula ESOP platform by meeting only; its RFC 9727 api-catalog lists just website backend routes (a stock-market widget feed and a POST-only chat route) and names a service-doc host, village-docs.villagelabs.com, that does not resolve, so no public API, docs or contract exists.
  evidence:
  - status: 200
    url: https://www.villagelabs.com/
  - status: 200
    url: https://www.villagelabs.com/.well-known/api-catalog
  - status: 0
    url: https://village-docs.villagelabs.com/
  - status: 200
    url: https://www.villagelabs.com/api/stock-market-data
  - status: 404
    url: https://www.villagelabs.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Village Labs is a Brooklyn, New York company (Y Combinator-backed) building AI software for Employee Stock Ownership Plans (ESOPs) and the advisory firms that serve them. Its Peninsula platform connects ESOP client data, firm knowledge, workflows and specialized agents (Kelso, Agent Factory), alongside a Repurchase Forecasting product, AI Transformation implementation services, and a public ESOP map and Form 5500 database. It publishes no public developer API.
layout: provider
modified: '2026-12-24'
name: Village Labs
nav: Providers
network: true
overview: 'Village Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, ESOP, Employee Ownership, Artificial Intelligence, and AI Agents.


  Village Labs'' developer surface includes engineering blog and 13 more developer resources.'
plans:
- name: Village Labs Plans Pricing
  plan_count: 0
  slug: village-labs-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Village Labs Rate Limits
  slug: village-labs-rate-limits
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    base: 12.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.94
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Village Labs Domain Security
  slug: village-labs-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Village Labs Vulnerability Disclosure
  slug: village-labs-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: village-labs
tags:
- Company
- ESOP
- Employee Ownership
- Artificial Intelligence
- AI Agents
- Financial Services
- Retirement Plans
website: https://www.villagelabs.com/
---
