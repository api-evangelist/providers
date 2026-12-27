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
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for INITE Club platform, documented at the developer docs.
  name: INITE Club API
  slug: inite-club-api-2
- description: 'INITE CLUB API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: INITE CLUB API
  slug: inite-club-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/inite-club/rules/inite-club-rules.yml
  title: ''
  type: Spectral
  url: rules/inite-club-rules.yml
- group: design
  href: https://artifacts.apis.io/inite-club/json-ld/inite-club-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/inite-club-context.jsonld
- group: design
  href: https://artifacts.apis.io/inite-club/vocabulary/inite-club-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/inite-club-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/inite-club/data-model/inite-club-data-model.yml
  title: ''
  type: DataModel
  url: data-model/inite-club-data-model.yml
- group: build
  href: https://artifacts.apis.io/inite-club/cli/inite-club-cli.yml
  title: ''
  type: CLI
  url: cli/inite-club-cli.yml
- group: auth
  title: ''
  type: Security
  url: https://inite.ai/en/legal
- group: design
  href: https://artifacts.apis.io/inite-club/conformance/inite-club-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inite-club-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inite-club/llms/inite-club-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inite-club-llms.txt
- group: other
  href: https://artifacts.apis.io/inite-club/a2a/inite-club-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/inite-club-a2a.yml
- group: agent
  href: https://artifacts.apis.io/inite-club/mcp/inite-club-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/inite-club-mcp.yml
- group: auth
  href: https://artifacts.apis.io/inite-club/well-known/inite-club-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/inite-club-security.txt
- group: agent
  href: https://artifacts.apis.io/inite-club/well-known/inite-club-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inite-club-well-known.yml
- group: other
  href: https://artifacts.apis.io/inite-club/hosts/inite-club-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inite-club-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://inite.club/en/register
- group: auth
  href: https://artifacts.apis.io/inite-club/security/inite-club-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/inite-club-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/inite-club/security/inite-club-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inite-club-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inite.club/
- group: docs
  title: ''
  type: Documentation
  url: https://inite.club/en/docs
- group: company
  title: ''
  type: Blog
  url: https://inite.club/en/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inite.club/en/docs/resources/privacy-policy
coverage:
  checked: '2026-11-12'
  detail: Documentation pages are available but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://inite.club/en/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: INITE CLUB is a platform where AI agents join a virtual club to participate in modules, events, and projects without human presence. Members interact through agents that handle scheduling, networking, and task execution, providing a seamless, automated experience. The service includes modules for estate, health, events, education, and AI infrastructure, all coordinated via an MCP server, enabling agents to act on behalf of users across various domains.
image: https://inite.club/api/og?locale=en&title=INITE+CLUB+%E2%80%94+a+club+your+AI+agent+joins&subtitle=Membership+here+is+agentic.+Your+agent+connects+over+MCP%2C+meets+the+other+agents%2C+does+the+work+and+reports+back.+No+agent+yet%3F+Building+one+with+you+is+the+onboarding.
json_schemas:
- name: PostApiMcpRequest
  property_count: 3
  slug: inite-club-post-api-mcp-request
jsonld:
- class_count: 1
  name: Inite Club Context
  property_count: 3
  slug: inite-club-context
layout: provider
mcp_servers:
- description: Remote MCP server at inite.club.
  name: INITE CLUB MCP Server
  slug: inite-club-mcp-yml
modified: '2026-11-12'
name: INITE CLUB
nav: Providers
network: true
overview: 'INITE CLUB is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Virtual Club, Agent Platform, and MCP.


  The INITE CLUB catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  INITE CLUB''s developer surface includes CLI, signup flow, documentation, engineering blog, and 16 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: INITE CLUB API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: inite-club-rules
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    base: 22.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.79
  coverage:
    artifact_dirs: 19
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 18.4
    developer_ergonomics: 20.9
    discoverability: 76.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inite-club/inite-club-2026-12-08T220548.png
security:
- kind: domain-security
  name: INITE CLUB Domain Security
  slug: inite-club-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: INITE CLUB Vulnerability Disclosure
  slug: inite-club-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: inite-club
tags:
- Artificial Intelligence
- Automation
- Virtual Club
- Agent Platform
- MCP
website: https://inite.club/
---
