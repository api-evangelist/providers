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
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: QRvote Agentic Access
  operation_count: 21
  slug: qrvote-org-agentic-access
  summary_line: 21 operations · 12 acting
api_count: 1
apis:
- baseURL: https://qrvote.org
  baseurl_source: declared
  description: The Admin API from QRvote — 17 operation(s) for admin.
  name: QRvote Admin API
  slug: qrvote-org-admin-api
- baseURL: https://qrvote.org
  baseurl_source: declared
  description: The C API from QRvote — 2 operation(s) for c.
  name: QRvote C API
  slug: qrvote-org-c-api
- baseURL: https://qrvote.org
  baseurl_source: declared
  description: The Health API from QRvote — 1 operation(s) for health.
  name: QRvote Health API
  slug: qrvote-org-health-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/qrvote-org/agentic-access/qrvote-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/qrvote-org-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/qrvote-org/rules/qrvote-org-rules.yml
  title: ''
  type: Spectral
  url: rules/qrvote-org-rules.yml
- group: design
  href: https://artifacts.apis.io/qrvote-org/json-ld/qrvote-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/qrvote-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/qrvote-org/vocabulary/qrvote-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/qrvote-org-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/qrvote-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/qrvote-org/data-model/qrvote-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qrvote-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/qrvote-org/errors/qrvote-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/qrvote-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/qrvote-org/conformance/qrvote-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qrvote-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/qrvote-org/llms/qrvote-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qrvote-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/qrvote-org/mcp/qrvote-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/qrvote-org-mcp.yml
- group: agent
  href: https://artifacts.apis.io/qrvote-org/well-known/qrvote-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qrvote-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/qrvote-org/hosts/qrvote-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qrvote-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/qrvote-org/vendors/qrvote-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qrvote-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/qrvote-org/scopes/qrvote-org-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/qrvote-org-scopes.yml
- group: auth
  href: https://artifacts.apis.io/qrvote-org/authentication/qrvote-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qrvote-org-authentication.yml
- group: auth
  href: https://artifacts.apis.io/qrvote-org/security/qrvote-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qrvote-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qrvote.org/
created: '2026-11-22'
description: QRvote is a free web application that enables organizers to run QR code based contests, surveys, quizzes, scavenger hunts, live Q&A, ideas boards, nominations and message walls at in‑person events. Participants simply scan a QR code with any phone camera – no app, account or sign‑up required. The platform supports multi‑language voting, anti‑cheat limits, printable materials, and real‑time result displays, all offered for free.
json_schemas:
- name: Campaign
  property_count: 28
  slug: qrvote-org-campaign
- name: Health
  property_count: 2
  slug: qrvote-org-health
jsonld:
- class_count: 3
  name: Qrvote Org Context
  property_count: 31
  slug: qrvote-org-context
layout: provider
mcp_servers:
- description: Remote MCP server at qrvote.org.
  name: QRvote MCP Server
  slug: qrvote-org-mcp-yml
modified: '2026-11-22'
name: QRvote
nav: Providers
network: true
overview: 'QRvote publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Admin API, C API, and Health API. Tagged areas include QR Codes, Voting, Surveys, Quizzes, and Scavenger Hunts.


  The QRvote catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  QRvote''s developer surface includes authentication and 16 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: QRvote API Rules
  rule_count: 56
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 6
  slug: qrvote-org-rules
scopes:
- name: QRvote Scopes
  scope_count: 2
  slug: qrvote-org-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.76
  coverage:
    artifact_dirs: 21
    catalog_earned: 54.2
    catalog_earned_first_party: 0.0
    catalog_gap: 60.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 63.7
    developer_ergonomics: 17.9
    discoverability: 81.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: QRvote Authentication
  slug: qrvote-org-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: QRvote Domain Security
  slug: qrvote-org-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
skill_count: 1
skills:
- name: get-campaign
  slug: qrvote-org-get-campaign
  url: https://artifacts.apis.io/qrvote-org/skills/qrvote-org-get-campaign.md
slug: qrvote-org
tags:
- QR Codes
- Voting
- Surveys
- Quizzes
- Scavenger Hunts
- Free
website: https://qrvote.org/
---
