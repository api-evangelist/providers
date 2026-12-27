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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Renor provides a unified memory platform for AI agents, with documentation at https://renor.mintlify.app/
  name: Renor API
  slug: renor-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/renor-cloud/plans/renor-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/renor-cloud-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/renor-cloud/llms/renor-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/renor-cloud-llms.txt
- group: auth
  href: https://artifacts.apis.io/renor-cloud/well-known/renor-cloud-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/renor-cloud-security.txt
- group: auth
  href: https://artifacts.apis.io/renor-cloud/well-known/renor-cloud-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/renor-cloud-app-security.txt
- group: agent
  href: https://artifacts.apis.io/renor-cloud/well-known/renor-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/renor-cloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/renor-cloud/hosts/renor-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/renor-cloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/renor-cloud/vendors/renor-cloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/renor-cloud-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://renor.cloud/security
- group: company
  title: ''
  type: Newsroom
  url: https://renor.cloud/press
- group: start
  title: ''
  type: Login
  url: https://app.renor.cloud/login
- group: auth
  href: https://artifacts.apis.io/renor-cloud/security/renor-cloud-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/renor-cloud-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/renor-cloud/security/renor-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/renor-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://renor.cloud/
- group: docs
  title: ''
  type: Documentation
  url: https://renor.mintlify.app/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://renor.mintlify.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://renor.cloud/pricing
- group: company
  title: ''
  type: Blog
  url: https://renor.cloud/blog/
- group: operate
  title: ''
  type: Support
  url: https://renor.cloud/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.renor.cloud
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://renor.cloud/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://renor.cloud/terms
coverage:
  checked: '2026-11-23'
  detail: Documentation is public but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://renor.mintlify.app/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Renor provides a unified memory platform for AI coding agents such as Claude Code, Codex, and Cursor. It allows developers to store facts, configurations, and data once, enabling multiple agents to recall and act on shared information. The service offers quick setup, secure storage, and export capabilities in Markdown, supporting seamless integration into AI workflows. Renor emphasizes privacy, security, and easy onboarding, with documentation, pricing, and support readily available.
image: https://renor.cloud/og-image.png
layout: provider
modified: '2026-11-23'
name: Renor
nav: Providers
network: true
overview: 'Renor is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Memory, Platform, Developer Tools, and Cloud.


  Renor''s developer surface includes documentation, pricing, engineering blog, support, and 17 more developer resources.'
plans:
- name: Renor Plans Pricing
  plan_count: 2
  slug: renor-cloud-plans-pricing
random_paper: 10
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 25.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.39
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
    discoverability: 76.8
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Renor Domain Security
  slug: renor-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Renor Vulnerability Disclosure
  slug: renor-cloud-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: renor-cloud
tags:
- Artificial Intelligence
- Memory
- Platform
- Developer Tools
- Cloud
website: https://renor.cloud/
---
