---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Fixter API provides monitoring and error tracking capabilities. Documentation is at https://docs.fixter.dev/.
  name: Fixter API
  slug: fixter-api
- description: 'Fixter API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Fixter API
  slug: fixter-dev-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/fixter-dev/plans/fixter-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fixter-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fixter-dev/rules/fixter-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/fixter-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/fixter-dev/vocabulary/fixter-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fixter-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fixter-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/fixter-dev/security/fixter-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/fixter-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fixter-dev/authentication/fixter-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fixter-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/fixter-dev/conformance/fixter-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fixter-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fixter-dev/llms/fixter-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fixter-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/fixter-dev/well-known/fixter-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fixter-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/fixter-dev/well-known/fixter-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fixter-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/fixter-dev/hosts/fixter-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fixter-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/fixter-dev/vendors/fixter-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fixter-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fixter.dev/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fixter.dev/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://fixter.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://fixter.dev/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.fixter.dev/reference/querysql/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fixter.dev/getting-started/introduction/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fixter.dev/
- group: auth
  href: https://artifacts.apis.io/fixter-dev/security/fixter-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fixter-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fixter-dev/security/fixter-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fixter-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fixter.dev/
coverage:
  checked: '2026-11-08'
  detail: Documentation is publicly available but no OpenAPI, GraphQL, AsyncAPI, or other machine‑readable spec is published.
  evidence:
  - status: 200
    url: https://docs.fixter.dev/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: 'Fixter finds and fixes the issues in your app in production, from your coding agent: errors, failing infrastructure, slow requests and downtime. It offers AI‑native monitoring, error tracking, and uptime monitoring for small engineering teams, with automatic root‑cause analysis and no dashboards.'
image: https://fixter.dev/og-image-v3.png
layout: provider
modified: '2026-11-08'
name: Fixter
nav: Providers
network: true
overview: 'Fixter is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Monitoring, Artificial Intelligence, APM, Error Tracking, and MCP.


  The Fixter catalog on APIs.io includes 1 Spectral governance ruleset.


  Fixter''s developer surface includes authentication, pricing, engineering blog, API reference, getting-started guide, documentation, and 16 more developer resources.'
plans:
- name: Fixter Plans Pricing
  plan_count: 4
  slug: fixter-dev-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Fixter API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: fixter-dev-rules
scopes:
- name: Fixter Scopes
  scope_count: 0
  slug: fixter-dev-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 37.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.19
      facet: regulatory
      mean: 15.1
      score: 36.4
      weight: 0.15
    base: 33.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.09
  coverage:
    artifact_dirs: 19
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 48.1
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fixter-dev/fixter-dev-2026-12-08T205736.png
security:
- kind: authentication
  name: Fixter Authentication
  slug: fixter-dev-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Fixter Domain Security
  slug: fixter-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fixter Vulnerability Disclosure
  slug: fixter-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: fixter-dev
tags:
- Monitoring
- Artificial Intelligence
- APM
- Error Tracking
- MCP
website: https://fixter.dev/
---
