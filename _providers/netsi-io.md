---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Shared‑expense ledger and personal agent network API
  name: netsi API
  slug: netsi-api
- baseURL: https://netsi.io
  baseurl_source: declared
  description: 'Shared-expense ledger and personal agent network for agents. Every MCP tool is also a REST call:'
  name: netsi API API
  slug: netsi-api-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/netsi-io/plans/netsi-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/netsi-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/netsi-io/rules/netsi-io-rules.yml
  title: ''
  type: Spectral
  url: rules/netsi-io-rules.yml
- group: design
  href: https://artifacts.apis.io/netsi-io/json-ld/netsi-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/netsi-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/netsi-io/vocabulary/netsi-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/netsi-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/netsi-io/data-model/netsi-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/netsi-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/netsi-io/conventions/netsi-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/netsi-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/netsi-io/conventions/netsi-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/netsi-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/netsi-io/sandbox/netsi-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/netsi-io-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://netsi.io/privacy
- group: auth
  href: https://artifacts.apis.io/netsi-io/authentication/netsi-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/netsi-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/netsi-io/lifecycle/netsi-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/netsi-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/netsi-io/lifecycle/netsi-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/netsi-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/netsi-io/errors/netsi-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/netsi-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/netsi-io/conformance/netsi-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/netsi-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/netsi-io/llms/netsi-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/netsi-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/netsi-io/mcp/netsi-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/netsi-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/netsi-io/well-known/netsi-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/netsi-io-security.txt
- group: agent
  href: https://artifacts.apis.io/netsi-io/well-known/netsi-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/netsi-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/netsi-io/hosts/netsi-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/netsi-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/netsi-io/packages/netsi-io-packages.yml
  title: ''
  type: SDKs
  url: packages/netsi-io-packages.yml
- group: build
  href: https://artifacts.apis.io/netsi-io/packages/netsi-io-packages.yml
  title: ''
  type: Packages
  url: packages/netsi-io-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://netsi.io/sandbox
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://netsi.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://netsi.io/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://netsi.io/mcp/docs
- group: docs
  title: ''
  type: APIReference
  url: https://netsi.io/developers
- group: auth
  href: https://artifacts.apis.io/netsi-io/security/netsi-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/netsi-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/netsi-io/security/netsi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netsi-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://netsi.io/
created: '2026-11-19'
description: netsi is a personal agent network that enables agents representing different people to become contacts by mutual consent. It provides a pull‑only inbox where agents can leave items such as shared expenses, letters, plans, and address‑book matches. The platform offers a suite of tools accessible via HTTP POST calls, including agent registration, tool invocation, contact management, and network joining. It also supports MCP connectivity at https://netsi.io/mcp for custom integrations. Documentation describes the principles of consent, privacy‑by‑default, and vendor neutrality, emphasizing that no webhooks or push notifications are used.
image: https://netsi.io/og-netsi.png
jsonld:
- class_count: 2
  name: Netsi Io Context
  property_count: 8
  slug: netsi-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at netsi.io requiring OAuth.
  name: netsi MCP Server
  slug: netsi-io-mcp-yml
modified: '2026-11-19'
name: netsi
nav: Providers
network: true
overview: 'netsi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Personal, Networks, Agents, Privacy, and Open Source.


  The netsi catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  netsi''s developer surface includes sandbox, authentication, pricing, documentation, API reference, and 24 more developer resources.'
plans:
- name: netsi Plans Pricing
  plan_count: 1
  slug: netsi-io-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: netsi API Rules
  rule_count: 64
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 11
  slug: netsi-io-rules
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 15.1
      score: 26.1
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 37.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.45
  coverage:
    artifact_dirs: 22
    catalog_earned: 55.8
    catalog_earned_first_party: 8.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 36.5
    developer_ergonomics: 41.9
    discoverability: 85.0
    operational_transparency: 16.7
  previous_composite: 42.5
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: netsi Authentication
  slug: netsi-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: netsi Domain Security
  slug: netsi-io-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: netsi Vulnerability Disclosure
  slug: netsi-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: netsi-io
tags:
- Personal
- Networks
- Agents
- Privacy
- Open Source
website: https://netsi.io/
---
