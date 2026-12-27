---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Hacker Bob Agentic Access
  operation_count: 7
  slug: hackerbob-ai-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://hackerbob.ai
  baseurl_source: declared
  description: Natural-language search over the public record index.
  name: Hacker Bob NL Web API
  slug: hackerbob-ai-nlweb-api
- baseURL: https://hackerbob.ai
  baseurl_source: declared
  description: Cleared vulnerability records from Michalis Vasileiadis's research portfolio; Hacker Bob's assistance varied by case.
  name: Hacker Bob Public CVE records API
  slug: hackerbob-ai-public-cve-records-api
- baseURL: https://hackerbob.ai
  baseurl_source: declared
  description: Service metadata and capability discovery.
  name: Hacker Bob Service API
  slug: hackerbob-ai-service-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/hackerbob-ai/capabilities/hackerbob-ai-capability-edges.yml
  title: Hacker Bob Business Capability Map
  type: CapabilityMap
  url: capabilities/hackerbob-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hackerbob-ai/agentic-access/hackerbob-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hackerbob-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/hackerbob-ai/rules/hackerbob-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/hackerbob-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/hackerbob-ai/json-ld/hackerbob-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hackerbob-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/hackerbob-ai/vocabulary/hackerbob-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hackerbob-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hackerbob-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hackerbob-ai/data-model/hackerbob-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hackerbob-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/hackerbob-ai/conventions/hackerbob-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hackerbob-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/hackerbob-ai/conventions/hackerbob-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hackerbob-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/hackerbob-ai/sandbox/hackerbob-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hackerbob-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/hackerbob-ai/authentication/hackerbob-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hackerbob-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/hackerbob-ai/errors/hackerbob-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hackerbob-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hackerbob-ai/conformance/hackerbob-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hackerbob-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hackerbob-ai/llms/hackerbob-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hackerbob-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/hackerbob-ai/a2a/hackerbob-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hackerbob-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/hackerbob-ai/mcp/hackerbob-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/hackerbob-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hackerbob-ai/mcp/hackerbob-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hackerbob-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hackerbob-ai/well-known/hackerbob-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hackerbob-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/hackerbob-ai/hosts/hackerbob-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hackerbob-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/hackerbob-ai/vendors/hackerbob-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hackerbob-ai-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://hackerbob.ai/api/v1/sandbox
- group: build
  title: ''
  type: SDKs
  url: https://hackerbob.ai/sdk/index.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hackerbob.ai/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hackerbob.ai/developers
- group: docs
  title: ''
  type: APIReference
  url: https://hackerbob.ai/api-reference
- group: auth
  href: https://artifacts.apis.io/hackerbob-ai/security/hackerbob-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hackerbob-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hackerbob.ai/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://hackerbob.ai/.well-known/agent-skills/index.json
created: '2026-11-10'
description: Hacker Bob provides autonomous offensive-security testing using public CVE receipts. It offers read‑only REST, Model Context Protocol, Agent‑to‑Agent, NLWeb, and WebMCP access to cleared public CVE records. Private beta assessments are operator‑supervised and human‑reviewed. The platform runs on Node.js 20+, is open‑source under Apache‑2.0, and aims to help security researchers automate vulnerability validation and reporting.
image: https://hackerbob.ai/og.png
json_schemas:
- name: BatchResponse
  property_count: 2
  slug: hackerbob-ai-batch-response
- name: Capabilities
  property_count: 8
  slug: hackerbob-ai-capabilities
- name: CveRecordPage
  property_count: 4
  slug: hackerbob-ai-cve-record-page
- name: CveRecord
  property_count: 4
  slug: hackerbob-ai-cve-record
- name: Health
  property_count: 4
  slug: hackerbob-ai-health
- name: Sandbox
  property_count: 10
  slug: hackerbob-ai-sandbox
jsonld:
- class_count: 12
  name: Hackerbob Ai Context
  property_count: 34
  slug: hackerbob-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at hackerbob.ai requiring OAuth.
  name: Hacker Bob MCP Server
  slug: hackerbob-ai-mcp-yml
modified: '2026-11-10'
name: Hacker Bob
nav: Providers
network: true
overview: 'Hacker Bob publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: NL Web API, Public CVE records API, and Service API. Tagged areas include Company, Security, Automation, CVE, and Offensive Security.


  The Hacker Bob catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hacker Bob''s developer surface includes sandbox, authentication, API reference, and 25 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Hacker Bob API Rules
  rule_count: 62
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 3
  slug: hackerbob-ai-rules
score:
  band: developing
  composite: 40.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 40.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.6
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 37.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 22.0
    contract_quality: 69.1
    developer_ergonomics: 43.6
    discoverability: 85.0
    operational_transparency: 0.0
  previous_composite: 40.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/hackerbob-ai/hackerbob-ai-2026-12-08T213718.png
security:
- kind: authentication
  name: Hacker Bob Authentication
  slug: hackerbob-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Hacker Bob Domain Security
  slug: hackerbob-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: hackerbob-ai-fetch-cve-records
  slug: hackerbob-ai-fetch-cve-records
  url: https://artifacts.apis.io/hackerbob-ai/skills/hackerbob-ai-fetch-cve-records.md
slug: hackerbob-ai
tags:
- Company
- Security
- Automation
- CVE
- Offensive Security
website: https://hackerbob.ai/
---
