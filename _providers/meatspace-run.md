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
  band: agent-aware
  dimensions:
    agent_card: flavored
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: meatspace-run Agentic Access
  operation_count: 10
  slug: meatspace-run-agentic-access
  summary_line: 10 operations · 4 acting
api_count: 1
apis:
- description: Flesh-in-the-loop service API allowing AI agents to submit content and receive human decisions.
  name: MeatSpace API
  slug: meatspace-api
- baseURL: https://meatspace.run
  baseurl_source: declared
  description: The Keys API from meatspace-run — 1 operation(s) for keys.
  name: meatspace-run Keys API
  slug: meatspace-run-keys-api
- baseURL: https://meatspace.run
  baseurl_source: declared
  conformant_ops: 0
  description: The Mcp API from meatspace-run — 1 operation(s) for mcp.
  name: meatspace-run MCP API
  slug: meatspace-run-mcp-api
- baseURL: https://meatspace.run
  baseurl_source: declared
  description: The Requests API from meatspace-run — 3 operation(s) for requests.
  name: meatspace-run Requests API
  slug: meatspace-run-requests-api
- baseURL: https://meatspace.run
  baseurl_source: declared
  description: The Review API from meatspace-run — 1 operation(s) for review.
  name: meatspace-run Review API
  slug: meatspace-run-review-api
- baseURL: https://meatspace.run
  baseurl_source: declared
  conformant_ops: 0
  description: The Status API from meatspace-run — 1 operation(s) for status.
  name: meatspace-run Status API
  slug: meatspace-run-status-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/meatspace-run/capabilities/meatspace-run-capability-edges.yml
  title: meatspace-run Business Capability Map
  type: CapabilityMap
  url: capabilities/meatspace-run-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/meatspace-run/agentic-access/meatspace-run-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/meatspace-run-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/meatspace-run/rules/meatspace-run-rules.yml
  title: ''
  type: Spectral
  url: rules/meatspace-run-rules.yml
- group: design
  href: https://artifacts.apis.io/meatspace-run/json-ld/meatspace-run-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/meatspace-run-context.jsonld
- group: design
  href: https://artifacts.apis.io/meatspace-run/vocabulary/meatspace-run-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/meatspace-run-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/meatspace-run/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/meatspace-run/data-model/meatspace-run-data-model.yml
  title: ''
  type: DataModel
  url: data-model/meatspace-run-data-model.yml
- group: design
  href: https://artifacts.apis.io/meatspace-run/errors/meatspace-run-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/meatspace-run-problem-types.yml
- group: design
  href: https://artifacts.apis.io/meatspace-run/conformance/meatspace-run-conformance.yml
  title: ''
  type: Conformance
  url: conformance/meatspace-run-conformance.yml
- group: agent
  href: https://artifacts.apis.io/meatspace-run/llms/meatspace-run-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meatspace-run-llms.txt
- group: other
  href: https://artifacts.apis.io/meatspace-run/a2a/meatspace-run-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/meatspace-run-a2a.yml
- group: agent
  href: https://artifacts.apis.io/meatspace-run/mcp/meatspace-run-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/meatspace-run-mcp.yml
- group: other
  href: https://artifacts.apis.io/meatspace-run/hosts/meatspace-run-hosts.yml
  title: ''
  type: Hosts
  url: hosts/meatspace-run-hosts.yml
- group: other
  href: https://artifacts.apis.io/meatspace-run/vendors/meatspace-run-vendors.yml
  title: ''
  type: Vendors
  url: vendors/meatspace-run-vendors.yml
- group: build
  title: ''
  type: SDKs
  url: https://meatspace.run/sdk/meatspace.js
- group: auth
  href: https://artifacts.apis.io/meatspace-run/authentication/meatspace-run-authentication.yml
  title: ''
  type: Authentication
  url: authentication/meatspace-run-authentication.yml
- group: auth
  href: https://artifacts.apis.io/meatspace-run/security/meatspace-run-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meatspace-run-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://meatspace.run/
- group: docs
  title: ''
  type: Documentation
  url: https://meatspace.run/docs
- group: docs
  title: ''
  type: APIReference
  url: https://meatspace.run/api/openapi
- group: start
  title: ''
  type: GettingStarted
  url: https://meatspace.run/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://meatspace.run/terms
- group: commercial
  href: https://artifacts.apis.io/meatspace-run/terms/meatspace-run-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/meatspace-run-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/meatspace-run/eligibility/meatspace-run-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/meatspace-run-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/meatspace-run/ai-preferences/meatspace-run-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/meatspace-run-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/meatspace-run/data-license/meatspace-run-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/meatspace-run-data-license.yml
created: '2026-10-30'
description: MeatSpace provides a human-in-the-loop API for AI agents, enabling subjective or ambiguous decisions to be routed to human reviewers. It offers REST, MCP, and a browser SDK, with instant API keys via POST /api/keys. Use cases include judgment, taste, approval, and tie‑breaks, while avoiding deterministic low‑stakes checks.
jsonld:
- class_count: 6
  name: Meatspace Run Context
  property_count: 27
  slug: meatspace-run-context
layout: provider
mcp_servers:
- description: Remote MCP server at meatspace.run.
  name: meatspace-run MCP Server
  slug: meatspace-run-mcp-yml
modified: '2026-10-30'
name: meatspace-run
nav: Providers
network: true
overview: 'meatspace-run publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Keys API, MCP API, Requests API, and 3 more. Tagged areas include Company, Artificial Intelligence, Human-in-the-loop, and Automation.


  The meatspace-run catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  meatspace-run''s developer surface includes authentication, documentation, API reference, getting-started guide, and 22 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: meatspace-run API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: meatspace-run-rules
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 15.1
      score: 14.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.48
  coverage:
    artifact_dirs: 26
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 63.6
    developer_ergonomics: 48.3
    discoverability: 63.3
    operational_transparency: 0.0
  previous_composite: 37.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/meatspace-run/meatspace-run-2026-11-03T135416.png
security:
- kind: authentication
  name: meatspace-run Authentication
  slug: meatspace-run-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: meatspace-run Domain Security
  slug: meatspace-run-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: meatspace-run-create-human-decision
  slug: meatspace-run-create-human-decision
  url: https://artifacts.apis.io/meatspace-run/skills/meatspace-run-create-human-decision.md
slug: meatspace-run
tags:
- Company
- Artificial Intelligence
- Human-in-the-loop
- Automation
website: https://meatspace.run/
---
