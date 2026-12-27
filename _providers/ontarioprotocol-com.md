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
    agent_skills: verified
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
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://ontarioprotocol.com
  baseurl_source: declared
  description: Ontario Protocol's x402 API for autonomous agents, wallets, and paid-API registries.
  name: Ontario Protocol Buyer API
  slug: ontario-protocol-buyer-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/ontarioprotocol-com/plans/ontarioprotocol-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ontarioprotocol-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ontarioprotocol-com/json-ld/ontarioprotocol-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ontarioprotocol-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ontarioprotocol-com/vocabulary/ontarioprotocol-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ontarioprotocol-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ontarioprotocol-com/data-model/ontarioprotocol-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ontarioprotocol-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://ontarioprotocol.com/legal
- group: design
  href: https://artifacts.apis.io/ontarioprotocol-com/conformance/ontarioprotocol-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ontarioprotocol-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ontarioprotocol-com/llms/ontarioprotocol-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ontarioprotocol-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ontarioprotocol-com/mcp/ontarioprotocol-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ontarioprotocol-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/ontarioprotocol-com/well-known/ontarioprotocol-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ontarioprotocol-com-security.txt
- group: agent
  href: https://artifacts.apis.io/ontarioprotocol-com/well-known/ontarioprotocol-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ontarioprotocol-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ontarioprotocol-com/hosts/ontarioprotocol-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ontarioprotocol-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ontarioprotocol-com/vendors/ontarioprotocol-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ontarioprotocol-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://ontarioprotocol.com/trust
- group: start
  title: ''
  type: Sandbox
  url: https://ontarioprotocol.com/sandbox/demo
- group: build
  title: ''
  type: SDKs
  url: https://ontarioprotocol.com/static/sdk/ontario_list_service.py
- group: operate
  title: ''
  type: ChangeLog
  url: https://ontarioprotocol.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://ontarioprotocol.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/ontarioprotocol-com/security/ontarioprotocol-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ontarioprotocol-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ontarioprotocol-com/security/ontarioprotocol-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ontarioprotocol-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ontarioprotocol.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ontarioprotocol.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://ontarioprotocol.com/docs/agent-payment-preflight
- group: commercial
  title: ''
  type: Pricing
  url: https://ontarioprotocol.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/x402-foundation
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://ontarioprotocol.com/.well-known/agent-skills/index.json
created: '2026-10-30'
description: Ontario Protocol provides a suite of agent‑payment verification tools and APIs that help developers ensure their x402 endpoints are readable, challenge‑correct, and discoverable. The platform offers documentation, pricing, and sandbox environments for testing agent payment flows, as well as intelligence and reporting features. It aims to improve trust and compliance for agents interacting with payment APIs, supporting public evidence publishing and readiness checks for API providers.
image: https://ontarioprotocol.com/static/ontario-o-mark-v6-512.png
jsonld:
- class_count: 4
  name: Ontarioprotocol Com Context
  property_count: 36
  slug: ontarioprotocol-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at ontarioprotocol.com.
  name: ontarioprotocol-com MCP Server
  slug: ontarioprotocol-com-mcp-yml
modified: '2026-10-30'
name: ontarioprotocol-com
nav: Providers
network: true
overview: 'ontarioprotocol-com is listed with 1 API on the [APIs.io](https://apis.io/) network: Ontario Protocol Buyer API. Tagged areas include Company, Payments, Verification, and Agents.


  The ontarioprotocol-com catalog on APIs.io includes 1 JSON-LD context.


  ontarioprotocol-com''s developer surface includes sandbox, changelog, API reference, documentation, getting-started guide, pricing, and 19 more developer resources.'
plans:
- name: ontarioprotocol-com Plans Pricing
  plan_count: 12
  slug: ontarioprotocol-com-plans-pricing
random_paper: 10
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 19.5
      score: 19.7
      weight: 0.15
    base: 40.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.36
  coverage:
    artifact_dirs: 19
    catalog_earned: 53.3
    catalog_earned_first_party: 12.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 8.3
    contract_quality: 41.0
    developer_ergonomics: 48.1
    discoverability: 76.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.4
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ontarioprotocol-com/ontarioprotocol-com-2026-11-03T140607.png
security:
- kind: domain-security
  name: ontarioprotocol-com Domain Security
  slug: ontarioprotocol-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: ontarioprotocol-com Vulnerability Disclosure
  slug: ontarioprotocol-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: ontario-find-api
  slug: ontarioprotocol-com-ontario-find-api
  url: https://artifacts.apis.io/ontarioprotocol-com/skills/ontarioprotocol-com-ontario-find-api.md
slug: ontarioprotocol-com
tags:
- Company
- Payments
- Verification
- Agents
website: https://ontarioprotocol.com/
---
