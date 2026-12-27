---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 36.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Glyt Agentic Access
  operation_count: 6
  slug: glyt-net-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- baseURL: https://glyt.net
  baseurl_source: declared
  description: The Receipts API from Glyt — 2 operation(s) for receipts.
  name: Glyt Receipts API
  slug: glyt-net-receipts-api
- baseURL: https://glyt.net
  baseurl_source: declared
  description: The Requests API from Glyt — 2 operation(s) for requests.
  name: Glyt Requests API
  slug: glyt-net-requests-api
- baseURL: https://glyt.net
  baseurl_source: declared
  description: The Verify API from Glyt — 1 operation(s) for verify.
  name: Glyt Verify API
  slug: glyt-net-verify-api
- baseURL: https://glyt.net
  baseurl_source: declared
  description: The .well Known API from Glyt — 1 operation(s) for .well known.
  name: Glyt .well Known API
  slug: glyt-net-well-known-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/glyt-net/capabilities/glyt-net-capability-edges.yml
  title: Glyt Business Capability Map
  type: CapabilityMap
  url: capabilities/glyt-net-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/glyt-net/agentic-access/glyt-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/glyt-net-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/glyt-net/rules/glyt-net-rules.yml
  title: ''
  type: Spectral
  url: rules/glyt-net-rules.yml
- group: design
  href: https://artifacts.apis.io/glyt-net/json-ld/glyt-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/glyt-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/glyt-net/vocabulary/glyt-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/glyt-net-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/glyt-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/glyt-net/data-model/glyt-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/glyt-net-data-model.yml
- group: auth
  href: https://artifacts.apis.io/glyt-net/security/glyt-net-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/glyt-net-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/glyt-net/errors/glyt-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/glyt-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/glyt-net/conformance/glyt-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/glyt-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/glyt-net/llms/glyt-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/glyt-net-llms.txt
- group: other
  href: https://artifacts.apis.io/glyt-net/a2a/glyt-net-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/glyt-net-a2a.yml
- group: build
  href: https://artifacts.apis.io/glyt-net/mcp/glyt-net-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/glyt-net-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/glyt-net/mcp/glyt-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/glyt-net-mcp.yml
- group: auth
  href: https://artifacts.apis.io/glyt-net/well-known/glyt-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/glyt-net-security.txt
- group: agent
  href: https://artifacts.apis.io/glyt-net/well-known/glyt-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/glyt-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/glyt-net/hosts/glyt-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/glyt-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/glyt-net/vendors/glyt-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/glyt-net-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://glyt.net/developers
- group: auth
  href: https://artifacts.apis.io/glyt-net/authentication/glyt-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/glyt-net-authentication.yml
- group: auth
  href: https://artifacts.apis.io/glyt-net/security/glyt-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/glyt-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/glyt-net/security/glyt-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glyt-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://glyt.net/
created: '2026-11-10'
description: Glyt provides a human‑in‑the‑loop approval service for autonomous agents. Agents request specific actions to be approved by a human operator, receiving a cryptographically‑bound receipt that downstream services can verify offline. The platform integrates with the Colony for authentication and emphasizes secure, key‑less interactions, aiming to enable safe autonomous operations across various applications.
json_schemas:
- name: CreateRequest
  property_count: 4
  slug: glyt-net-create-request
- name: ReceiptEnvelope
  property_count: 0
  slug: glyt-net-receipt-envelope
- name: RequestView
  property_count: 7
  slug: glyt-net-request-view
- name: VerifyRequest
  property_count: 4
  slug: glyt-net-verify-request
- name: VerifyResult
  property_count: 5
  slug: glyt-net-verify-result
jsonld:
- class_count: 5
  name: Glyt Net Context
  property_count: 19
  slug: glyt-net-context
layout: provider
mcp_servers:
- description: Remote MCP server at glyt.net.
  name: Glyt MCP Server
  slug: glyt-net-mcp-yml
modified: '2026-11-10'
name: Glyt
nav: Providers
network: true
overview: 'Glyt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Receipts API, Requests API, Verify API, and 1 more. Tagged areas include Company, Human-in-the-loop, Agent-Approval, Security, and Automation.


  The Glyt catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Glyt''s developer surface includes API reference, authentication, and 21 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Glyt API Rules
  rule_count: 54
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 1
  slug: glyt-net-rules
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.11
  coverage:
    artifact_dirs: 23
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 69.8
    developer_ergonomics: 20.3
    discoverability: 81.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/glyt-net/glyt-net-2026-12-08T212602.png
security:
- kind: authentication
  name: Glyt Authentication
  slug: glyt-net-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Glyt Domain Security
  slug: glyt-net-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Glyt Vulnerability Disclosure
  slug: glyt-net-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: glyt-net-approval-workflow
  slug: glyt-net-approval-workflow
  url: https://artifacts.apis.io/glyt-net/skills/glyt-net-approval-workflow.md
slug: glyt-net
tags:
- Company
- Human-in-the-loop
- Agent-Approval
- Security
- Automation
website: https://glyt.net/
---
