---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Khoa Phan Engineering Agentic Access
  operation_count: 17
  slug: khoaphan-dev-agentic-access
  summary_line: 17 operations · 9 acting
api_count: 1
apis:
- baseURL: https://a2a-live-node.khoap1220.workers.dev
  baseurl_source: declared
  description: The A2a API from Khoa Phan Engineering, for a2a.
  name: Khoa Phan Engineering A2a API
  slug: khoaphan-dev-a2a-api
- baseURL: https://a2a-live-node.khoap1220.workers.dev
  baseurl_source: declared
  description: The Erc8004 API from Khoa Phan Engineering, for erc8004.
  name: Khoa Phan Engineering Erc8004 API
  slug: khoaphan-dev-erc8004-api
- baseURL: https://a2a-live-node.khoap1220.workers.dev
  baseurl_source: declared
  description: The Federation API from Khoa Phan Engineering, for federation.
  name: Khoa Phan Engineering Federation API
  slug: khoaphan-dev-federation-api
- baseURL: https://a2a-live-node.khoap1220.workers.dev
  baseurl_source: declared
  description: The Intel API from Khoa Phan Engineering, for intel.
  name: Khoa Phan Engineering Intel API
  slug: khoaphan-dev-intel-api
- baseURL: https://a2a-live-node.khoap1220.workers.dev
  baseurl_source: declared
  description: The Signals API from Khoa Phan Engineering, for signals.
  name: Khoa Phan Engineering Signals API
  slug: khoaphan-dev-signals-api
- baseURL: https://a2a-live-node.khoap1220.workers.dev
  baseurl_source: declared
  description: The X402 API from Khoa Phan Engineering, for x402.
  name: Khoa Phan Engineering X402 API
  slug: khoaphan-dev-x402-api
artifact_total: 13
common:
- group: design
  title: ''
  type: Webhooks
  url: https://khoaphan.dev/webhooks/
- group: agent
  href: https://artifacts.apis.io/khoaphan-dev/mcp/khoaphan-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/khoaphan-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/khoaphan-dev/agentic-access/khoaphan-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/khoaphan-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/khoaphan-dev/rate-limits/khoaphan-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/khoaphan-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/khoaphan-dev/plans/khoaphan-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/khoaphan-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/khoaphan-dev/rules/khoaphan-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/khoaphan-dev-rules.yml
- group: agent
  href: https://artifacts.apis.io/khoaphan-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/khoaphan-dev/conventions/khoaphan-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/khoaphan-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/khoaphan-dev/errors/khoaphan-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/khoaphan-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/khoaphan-dev/conformance/khoaphan-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/khoaphan-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/khoaphan-dev/llms/khoaphan-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/khoaphan-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/khoaphan-dev/a2a/khoaphan-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/khoaphan-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/khoaphan-dev/well-known/khoaphan-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/khoaphan-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/khoaphan-dev/hosts/khoaphan-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/khoaphan-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/khoaphan-dev/vendors/khoaphan-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/khoaphan-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/khoaphan-dev/packages/khoaphan-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/khoaphan-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/khoaphan-dev/packages/khoaphan-dev-packages.yml
  title: ''
  type: Packages
  url: packages/khoaphan-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/khoaphan-dev/security/khoaphan-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/khoaphan-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://khoaphan.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://khoaphan.dev/a2a-iq/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/khoap1220-hue
- group: commercial
  title: ''
  type: Pricing
  url: https://khoaphan.dev/services/
- group: company
  title: ''
  type: Blog
  url: https://khoaphan.dev/writing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://khoaphan.dev/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://khoaphan.dev/privacy/
created: '2026-12-23'
description: 'Khoa Phan Engineering (khoaphan.dev) is the independent practice of Khoa Phan, a Vietnam-based (UTC+7) systems engineer offering fixed-scope, written-async engineering sprints: webhook and API reliability fixes, custom Model Context Protocol (MCP) servers, custom Zapier apps, and A2A v1.0 / MCP security hardening. The practice operates a public A2A v1.0.1 agent node (HTTP+JSON and JSON-RPC 2.0) with a published OpenAPI, serves a signed A2A Agent Card, and publishes MCP servers to the official MCP Registry (including the a2a-iq-mcp "A2A v1.0 & MCP Agent IQ Benchmark" under which it was first harvested) plus MIT-licensed security packages on PyPI.'
image: https://khoaphan.dev/og-image.png
layout: provider
mcp_servers:
- description: ''
  name: Khoa Phan Engineering MCP servers
  slug: khoa-phan-engineering-mcp-servers
modified: '2026-12-23'
name: Khoa Phan Engineering
nav: Providers
network: true
overview: 'Khoa Phan Engineering publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including A2a API, Erc8004 API, Federation API, and 3 more. Tagged areas include Company, A2A, MCP, AI Agents, and Agent Security.


  The Khoa Phan Engineering catalog on APIs.io includes 1 Spectral governance ruleset.


  Khoa Phan Engineering''s developer surface includes documentation, pricing, engineering blog, and 22 more developer resources.'
plans:
- name: Khoa Phan Engineering Plans Pricing
  plan_count: 4
  slug: khoaphan-dev-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: Khoa Phan Engineering Rate Limits
  slug: khoaphan-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Khoa Phan Engineering API Rules
  rule_count: 42
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 2
  slug: khoaphan-dev-rules
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.61
  coverage:
    artifact_dirs: 20
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 43.8
    developer_ergonomics: 20.3
    discoverability: 71.7
    operational_transparency: 31.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Khoa Phan Engineering Domain Security
  slug: khoaphan-dev-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: discover-a2a-federation
  slug: khoaphan-dev-discover-a2a-federation
  url: https://artifacts.apis.io/khoaphan-dev/skills/khoaphan-dev-discover-a2a-federation.md
slug: khoaphan-dev
tags:
- Company
- A2A
- MCP
- AI Agents
- Agent Security
- Consulting
- Webhook
website: https://khoaphan.dev/
---
