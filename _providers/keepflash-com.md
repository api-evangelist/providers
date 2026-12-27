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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 1
  name: KeepFlash Agentic Access
  operation_count: 6
  slug: keepflash-com-agentic-access
  summary_line: 6 operations · 5 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://keepflash.com
  baseurl_source: declared
  description: Device-code authorization for Agent Access tokens.
  name: KeepFlash Agent authorization API
  slug: keepflash-com-agent-authorization-api
- baseURL: https://keepflash.com
  baseurl_source: declared
  description: Authenticated Model Context Protocol transport.
  name: KeepFlash MCP API
  slug: keepflash-com-mcp-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/keepflash-com/capabilities/keepflash-com-capability-edges.yml
  title: KeepFlash Business Capability Map
  type: CapabilityMap
  url: capabilities/keepflash-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/keepflash-com/agentic-access/keepflash-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/keepflash-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/keepflash-com/plans/keepflash-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/keepflash-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/keepflash-com/rules/keepflash-com-rules.yml
  title: ''
  type: Spectral
  url: rules/keepflash-com-rules.yml
- group: design
  href: https://artifacts.apis.io/keepflash-com/json-ld/keepflash-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/keepflash-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/keepflash-com/vocabulary/keepflash-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/keepflash-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/keepflash-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/keepflash-com/data-model/keepflash-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/keepflash-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/keepflash-com/changelog/keepflash-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/keepflash-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/keepflash-com/errors/keepflash-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/keepflash-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/keepflash-com/conformance/keepflash-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/keepflash-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/keepflash-com/llms/keepflash-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keepflash-com-llms.txt
- group: other
  href: https://artifacts.apis.io/keepflash-com/hosts/keepflash-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/keepflash-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/keepflash-com/vendors/keepflash-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/keepflash-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://keepflash.com/en/policies/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://keepflash.com/en/policies/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://keepflash.com/en/signin
- group: company
  title: ''
  type: Blog
  url: https://keepflash.com/en/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://keepflash.com/en/blog/tutorial/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://keepflash.com/en/changelog
- group: auth
  href: https://artifacts.apis.io/keepflash-com/authentication/keepflash-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/keepflash-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/keepflash-com/security/keepflash-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keepflash-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://keepflash.com/
created: '2026-11-13'
description: KeepFlash is an AI‑powered personal knowledge library that lets users save webpages, PDFs, videos, files, and notes in one searchable space. It offers AI‑assisted tagging, semantic search, topic page generation, and citation‑backed answers via integrated agents like Codex, Claude Code, and Cursor. The platform provides free plans with optional paid upgrades for more storage, advanced search, and higher AI limits, and includes read‑only MCP access for agents.
image: https://keepflash.com/en/og
json_schemas:
- name: DeviceCodeRequest
  property_count: 1
  slug: keepflash-com-device-code-request
- name: DeviceCodeResponse
  property_count: 6
  slug: keepflash-com-device-code-response
- name: DeviceTokenRequest
  property_count: 1
  slug: keepflash-com-device-token-request
- name: DeviceTokenResponse
  property_count: 3
  slug: keepflash-com-device-token-response
- name: JsonRpcRequest
  property_count: 4
  slug: keepflash-com-json-rpc-request
- name: JsonRpcResponse
  property_count: 4
  slug: keepflash-com-json-rpc-response
jsonld:
- class_count: 7
  name: Keepflash Com Context
  property_count: 18
  slug: keepflash-com-context
layout: provider
modified: '2026-11-13'
name: KeepFlash
nav: Providers
network: true
overview: 'KeepFlash publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Agent authorization API and MCP API. Tagged areas include Artificial Intelligence, Knowledge Management, Personal Knowledge Library, Productivity, and Search.


  The KeepFlash catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  KeepFlash''s developer surface includes changelog, engineering blog, getting-started guide, API reference, authentication, and 18 more developer resources.'
plans:
- name: KeepFlash Plans Pricing
  plan_count: 3
  slug: keepflash-com-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: KeepFlash API Rules
  rule_count: 56
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 3
  slug: keepflash-com-rules
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 18.4
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.91
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 69.8
    developer_ergonomics: 34.3
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/keepflash-com/keepflash-com-2026-12-08T222604.png
security:
- kind: authentication
  name: KeepFlash Authentication
  slug: keepflash-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: KeepFlash Domain Security
  slug: keepflash-com-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: keepflash-com-agent-authorization
  slug: keepflash-com-agent-authorization
  url: https://artifacts.apis.io/keepflash-com/skills/keepflash-com-agent-authorization.md
- name: keepflash-com-mcp-message-flow
  slug: keepflash-com-mcp-message-flow
  url: https://artifacts.apis.io/keepflash-com/skills/keepflash-com-mcp-message-flow.md
slug: keepflash-com
tags:
- Artificial Intelligence
- Knowledge Management
- Personal Knowledge Library
- Productivity
- Search
website: https://keepflash.com/
---
