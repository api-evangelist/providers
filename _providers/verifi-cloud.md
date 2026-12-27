---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 39.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Verifi Agentic Access
  operation_count: 5
  slug: verifi-cloud-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 1
apis:
- baseURL: https://verifi.cloud
  baseurl_source: declared
  description: Liveness and service metadata.
  name: Verifi Service API
  slug: verifi-cloud-service-api
- baseURL: https://verifi.cloud
  baseurl_source: declared
  description: The three-gate verification chain.
  name: Verifi Verify API
  slug: verifi-cloud-verify-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/verifi-cloud/agentic-access/verifi-cloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/verifi-cloud-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/verifi-cloud/rules/verifi-cloud-rules.yml
  title: ''
  type: Spectral
  url: rules/verifi-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/verifi-cloud/json-ld/verifi-cloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/verifi-cloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/verifi-cloud/vocabulary/verifi-cloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/verifi-cloud-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/verifi-cloud/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/verifi-cloud/data-model/verifi-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/verifi-cloud-data-model.yml
- group: design
  href: https://artifacts.apis.io/verifi-cloud/errors/verifi-cloud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/verifi-cloud-problem-types.yml
- group: design
  href: https://artifacts.apis.io/verifi-cloud/conformance/verifi-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/verifi-cloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/verifi-cloud/llms/verifi-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verifi-cloud-llms.txt
- group: agent
  href: https://artifacts.apis.io/verifi-cloud/mcp/verifi-cloud-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/verifi-cloud-mcp.yml
- group: other
  href: https://artifacts.apis.io/verifi-cloud/hosts/verifi-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/verifi-cloud-hosts.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://verifi.cloud/docs/get-started/
- group: docs
  title: ''
  type: Documentation
  url: https://verifi.cloud/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://verifi.cloud/llms.txt
- group: auth
  href: https://artifacts.apis.io/verifi-cloud/security/verifi-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verifi-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://verifi.cloud/
created: '2026-11-27'
description: Verifi provides a platform that connects AI agents with human experts for judgment, correction, or improved answers. Users can ask a real person a question, paying a small fee per request, with faster responses available for higher cost. The service aims to enhance AI reliability by incorporating human insight, offering pricing tiers for quick (within an hour) or standard (within a day) answers. It targets developers integrating human-in-the-loop capabilities into AI applications.
image: https://verifi.cloud/og-image.png
json_schemas:
- name: VerifyAccepted
  property_count: 29
  slug: verifi-cloud-verify-accepted
- name: VerifyRequest
  property_count: 4
  slug: verifi-cloud-verify-request
- name: VerifyState
  property_count: 27
  slug: verifi-cloud-verify-state
jsonld:
- class_count: 13
  name: Verifi Cloud Context
  property_count: 92
  slug: verifi-cloud-context
layout: provider
mcp_servers:
- description: Remote MCP server at verifi.cloud.
  name: Verifi MCP Server
  slug: verifi-cloud-mcp-yml
modified: '2026-11-27'
name: Verifi
nav: Providers
network: true
overview: 'Verifi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Service API and Verify API. Tagged areas include Company, Artificial Intelligence, Human-in-the-loop, Decision-Making, and Platform.


  The Verifi catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Verifi''s developer surface includes getting-started guide, documentation, API reference, and 13 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Verifi API Rules
  rule_count: 53
  severity_counts:
    error: 46
    hint: 0
    info: 3
    warn: 4
  slug: verifi-cloud-rules
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 15.1
      score: 5.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.53
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 66.5
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Verifi Domain Security
  slug: verifi-cloud-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: verifi-cloud-verify-process
  slug: verifi-cloud-verify-process
  url: https://artifacts.apis.io/verifi-cloud/skills/verifi-cloud-verify-process.md
slug: verifi-cloud
tags:
- Company
- Artificial Intelligence
- Human-in-the-loop
- Decision-Making
- Platform
website: https://verifi.cloud/
---
