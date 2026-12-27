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
  band_gated_from: agent-native
  dimensions:
    agent_card: near-conformant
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 1
  name: Touchstone Agentic Access
  operation_count: 16
  slug: touchstone-cv-agentic-access
  summary_line: 16 operations · 10 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://touchstone.cv
  baseurl_source: declared
  description: The Agent API from Touchstone — 7 operation(s) for agent.
  name: Touchstone Agent API
  slug: touchstone-cv-agent-api
- baseURL: https://touchstone.cv
  baseurl_source: declared
  description: The Auth API from Touchstone — 1 operation(s) for auth.
  name: Touchstone Auth API
  slug: touchstone-cv-auth-api
- baseURL: https://touchstone.cv
  baseurl_source: declared
  description: The Checkpoint API from Touchstone — 1 operation(s) for checkpoint.
  name: Touchstone Checkpoint API
  slug: touchstone-cv-checkpoint-api
- baseURL: https://touchstone.cv
  baseurl_source: declared
  description: The Cosign API from Touchstone — 1 operation(s) for cosign.
  name: Touchstone Cosign API
  slug: touchstone-cv-cosign-api
- baseURL: https://touchstone.cv
  baseurl_source: declared
  description: The D API from Touchstone — 1 operation(s) for d.
  name: Touchstone D API
  slug: touchstone-cv-d-api
- baseURL: https://touchstone.cv
  baseurl_source: declared
  description: The Mcp API from Touchstone — 1 operation(s) for mcp.
  name: Touchstone MCP API
  slug: touchstone-cv-mcp-api
- baseURL: https://touchstone.cv
  baseurl_source: declared
  description: The Recorders API from Touchstone — 1 operation(s) for recorders.
  name: Touchstone Recorders API
  slug: touchstone-cv-recorders-api
- baseURL: https://touchstone.cv
  baseurl_source: declared
  description: The .well Known API from Touchstone — 2 operation(s) for .well known.
  name: Touchstone .well Known API
  slug: touchstone-cv-well-known-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/touchstone-cv/capabilities/touchstone-cv-capability-edges.yml
  title: Touchstone Business Capability Map
  type: CapabilityMap
  url: capabilities/touchstone-cv-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/touchstone-cv/agentic-access/touchstone-cv-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/touchstone-cv-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/touchstone-cv/rules/touchstone-cv-rules.yml
  title: ''
  type: Spectral
  url: rules/touchstone-cv-rules.yml
- group: design
  href: https://artifacts.apis.io/touchstone-cv/json-ld/touchstone-cv-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/touchstone-cv-context.jsonld
- group: design
  href: https://artifacts.apis.io/touchstone-cv/vocabulary/touchstone-cv-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/touchstone-cv-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/touchstone-cv/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/touchstone-cv/data-model/touchstone-cv-data-model.yml
  title: ''
  type: DataModel
  url: data-model/touchstone-cv-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://touchstone.cv/developers
- group: design
  href: https://artifacts.apis.io/touchstone-cv/errors/touchstone-cv-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/touchstone-cv-problem-types.yml
- group: design
  href: https://artifacts.apis.io/touchstone-cv/conformance/touchstone-cv-conformance.yml
  title: ''
  type: Conformance
  url: conformance/touchstone-cv-conformance.yml
- group: agent
  href: https://artifacts.apis.io/touchstone-cv/llms/touchstone-cv-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/touchstone-cv-llms.txt
- group: other
  href: https://artifacts.apis.io/touchstone-cv/a2a/touchstone-cv-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/touchstone-cv-a2a.yml
- group: agent
  href: https://artifacts.apis.io/touchstone-cv/mcp/touchstone-cv-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/touchstone-cv-mcp.yml
- group: auth
  href: https://artifacts.apis.io/touchstone-cv/well-known/touchstone-cv-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/touchstone-cv-security.txt
- group: agent
  href: https://artifacts.apis.io/touchstone-cv/well-known/touchstone-cv-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/touchstone-cv-well-known.yml
- group: other
  href: https://artifacts.apis.io/touchstone-cv/hosts/touchstone-cv-hosts.yml
  title: ''
  type: Hosts
  url: hosts/touchstone-cv-hosts.yml
- group: other
  href: https://artifacts.apis.io/touchstone-cv/vendors/touchstone-cv-vendors.yml
  title: ''
  type: Vendors
  url: vendors/touchstone-cv-vendors.yml
- group: auth
  href: https://artifacts.apis.io/touchstone-cv/authentication/touchstone-cv-authentication.yml
  title: ''
  type: Authentication
  url: authentication/touchstone-cv-authentication.yml
- group: auth
  href: https://artifacts.apis.io/touchstone-cv/security/touchstone-cv-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/touchstone-cv-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/touchstone-cv/security/touchstone-cv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/touchstone-cv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://touchstone.cv/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://touchstone.cv/developers
- group: docs
  title: ''
  type: Documentation
  url: https://touchstone.cv/developers
- group: docs
  title: ''
  type: APIReference
  url: https://touchstone.cv/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://touchstone.cv/developers
- group: operate
  title: ''
  type: Support
  url: https://touchstone.cv/verify
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Touchstone-CV/touchstone-mcp
created: '2026-11-26'
description: Touchstone provides a tamper‑evident, externally‑anchored audit log for AI agents and the humans who run them. It records every source fetched, finding made, and commitment given, with cryptographic signatures and external timestamps, enabling proof, dispute settlement, debugging, and regulatory compliance while protecting privacy and ensuring data integrity.
image: https://touchstone.cv/icon-512.png
json_schemas:
- name: AppendRequest
  property_count: 6
  slug: touchstone-cv-append-request
- name: AppendResponse
  property_count: 4
  slug: touchstone-cv-append-response
jsonld:
- class_count: 3
  name: Touchstone Cv Context
  property_count: 11
  slug: touchstone-cv-context
layout: provider
mcp_servers:
- description: Remote MCP server at touchstone.cv.
  name: Touchstone MCP Server
  slug: touchstone-cv-mcp-yml
modified: '2026-11-26'
name: Touchstone
nav: Providers
network: true
overview: 'Touchstone publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Agent API, Auth API, Checkpoint API, and 5 more. Tagged areas include Artificial Intelligence, Security, Data Integrity, Audit Trail, and Black Box.


  The Touchstone catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Touchstone''s developer surface includes authentication, documentation, API reference, getting-started guide, support, and 22 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Touchstone API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: touchstone-cv-rules
score:
  band: developing
  composite: 40.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.6
  coverage:
    artifact_dirs: 22
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 65.6
    developer_ergonomics: 55.2
    discoverability: 85.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Touchstone Authentication
  slug: touchstone-cv-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Touchstone Domain Security
  slug: touchstone-cv-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Touchstone Vulnerability Disclosure
  slug: touchstone-cv-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: append-entry
  slug: touchstone-cv-append-entry
  url: https://artifacts.apis.io/touchstone-cv/skills/touchstone-cv-append-entry.md
slug: touchstone-cv
tags:
- Artificial Intelligence
- Security
- Data Integrity
- Audit Trail
- Black Box
website: https://touchstone.cv/
---
