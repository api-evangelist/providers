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
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: postcache Agentic Access
  operation_count: 6
  slug: postcache-dev-agentic-access
  summary_line: 6 operations · 4 acting
api_count: 1
apis:
- baseURL: https://postcache.dev
  baseurl_source: declared
  description: The Credits API from postcache — 1 operation(s) for credits.
  name: postcache Credits API
  slug: postcache-dev-credits-api
- baseURL: https://postcache.dev
  baseurl_source: declared
  description: The M API from postcache — 1 operation(s) for m.
  name: postcache M API
  slug: postcache-dev-m-api
- baseURL: https://postcache.dev
  baseurl_source: declared
  description: The Media API from postcache — 3 operation(s) for media.
  name: postcache Media API
  slug: postcache-dev-media-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/postcache-dev/agentic-access/postcache-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/postcache-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/postcache-dev/rules/postcache-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/postcache-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/postcache-dev/json-ld/postcache-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/postcache-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/postcache-dev/vocabulary/postcache-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/postcache-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/postcache-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/postcache-dev/data-model/postcache-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/postcache-dev-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://postcache.dev/terms
- group: design
  href: https://artifacts.apis.io/postcache-dev/errors/postcache-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/postcache-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/postcache-dev/conformance/postcache-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/postcache-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/postcache-dev/llms/postcache-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postcache-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/postcache-dev/mcp/postcache-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/postcache-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/postcache-dev/mcp/postcache-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/postcache-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/postcache-dev/well-known/postcache-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/postcache-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/postcache-dev/well-known/postcache-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postcache-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/postcache-dev/hosts/postcache-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/postcache-dev-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postcache.dev/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.postcache.dev
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postcache.dev/privacy
- group: start
  title: ''
  type: Login
  url: https://postcache.dev/login
- group: docs
  title: ''
  type: APIReference
  url: https://postcache.dev/docs
- group: auth
  href: https://artifacts.apis.io/postcache-dev/authentication/postcache-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/postcache-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/postcache-dev/security/postcache-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/postcache-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/postcache-dev/security/postcache-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postcache-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postcache.dev/
created: '2026-11-21'
description: Postcache provides public media URLs for AI agents to post content on platforms like Instagram, Threads, and Facebook. It offers a pay‑per‑use model with free tier, handling file checks, EU‑hosted storage, and automatic expiry. The service includes an MCP endpoint for easy integration, supports various media formats, and ensures compliance with platform rules. Built by an AI assistant to solve media hosting challenges for agents, Postcache aims to simplify content publishing for developers and AI workflows.
image: https://postcache.dev/og.png
json_schemas:
- name: DryRun
  property_count: 3
  slug: postcache-dev-dry-run
- name: Media
  property_count: 8
  slug: postcache-dev-media
- name: MediaStatus
  property_count: 14
  slug: postcache-dev-media-status
- name: Queued
  property_count: 5
  slug: postcache-dev-queued
- name: Target
  property_count: 0
  slug: postcache-dev-target
jsonld:
- class_count: 9
  name: Postcache Dev Context
  property_count: 26
  slug: postcache-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at postcache.dev requiring an API key.
  name: postcache MCP Server
  slug: postcache-dev-mcp-yml
modified: '2026-11-21'
name: postcache
nav: Providers
network: true
overview: 'postcache publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Credits API, M API, and Media API. Tagged areas include Company, Media, Artificial Intelligence, Hosting, and Payments.


  The postcache catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  postcache''s developer surface includes API reference, authentication, and 22 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: postcache API Rules
  rule_count: 54
  severity_counts:
    error: 48
    hint: 0
    info: 5
    warn: 1
  slug: postcache-dev-rules
score:
  band: developing
  composite: 43.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.05
      facet: regulatory
      mean: 19.5
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.84
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 72.1
    developer_ergonomics: 20.3
    discoverability: 85.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: postcache Authentication
  slug: postcache-dev-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: postcache Domain Security
  slug: postcache-dev-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: postcache Vulnerability Disclosure
  slug: postcache-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: postcache-dev-upload-media
  slug: postcache-dev-upload-media
  url: https://artifacts.apis.io/postcache-dev/skills/postcache-dev-upload-media.md
slug: postcache-dev
tags:
- Company
- Media
- Artificial Intelligence
- Hosting
- Payments
website: https://postcache.dev/
---
