---
access_model:
  confidence: low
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: ListDrop Agentic Access
  operation_count: 15
  slug: listdrop-co-agentic-access
  summary_line: 15 operations · 6 acting
api_count: 1
apis:
- baseURL: https://www.listdrop.co
  baseurl_source: declared
  description: Indexes and machine-readable docs.
  name: ListDrop Discovery API
  slug: listdrop-co-discovery-api
- baseURL: https://www.listdrop.co
  baseurl_source: declared
  description: Tell the team what broke or what's missing. Keyless; a human reads it.
  name: ListDrop Feedback API
  slug: listdrop-co-feedback-api
- baseURL: https://www.listdrop.co
  baseurl_source: declared
  description: Create lists for a user to claim.
  name: ListDrop Lists API
  slug: listdrop-co-lists-api
- baseURL: https://www.listdrop.co
  baseurl_source: declared
  description: Public content as markdown for agents.
  name: ListDrop Read API
  slug: listdrop-co-read-api
- baseURL: https://www.listdrop.co
  baseurl_source: declared
  description: Push notifications when a list's content changes (OAuth).
  name: ListDrop Webhooks API
  slug: listdrop-co-webhooks-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/listdrop-co/capabilities/listdrop-co-capability-edges.yml
  title: ListDrop Business Capability Map
  type: CapabilityMap
  url: capabilities/listdrop-co-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/listdrop-co/agentic-access/listdrop-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/listdrop-co-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/listdrop-co/rules/listdrop-co-rules.yml
  title: ''
  type: Spectral
  url: rules/listdrop-co-rules.yml
- group: design
  href: https://artifacts.apis.io/listdrop-co/json-ld/listdrop-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/listdrop-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/listdrop-co/vocabulary/listdrop-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/listdrop-co-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/listdrop-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/listdrop-co/data-model/listdrop-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/listdrop-co-data-model.yml
- group: design
  href: https://artifacts.apis.io/listdrop-co/errors/listdrop-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/listdrop-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/listdrop-co/conformance/listdrop-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/listdrop-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/listdrop-co/llms/listdrop-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/listdrop-co-llms.txt
- group: build
  href: https://artifacts.apis.io/listdrop-co/mcp/listdrop-co-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/listdrop-co-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/listdrop-co/mcp/listdrop-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/listdrop-co-mcp.yml
- group: agent
  href: https://artifacts.apis.io/listdrop-co/well-known/listdrop-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/listdrop-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/listdrop-co/hosts/listdrop-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/listdrop-co-hosts.yml
- group: auth
  href: https://artifacts.apis.io/listdrop-co/scopes/listdrop-co-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/listdrop-co-scopes.yml
- group: auth
  href: https://artifacts.apis.io/listdrop-co/authentication/listdrop-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/listdrop-co-authentication.yml
- group: auth
  href: https://artifacts.apis.io/listdrop-co/security/listdrop-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/listdrop-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://listdrop.co/
- group: docs
  title: ''
  type: Documentation
  url: https://www.listdrop.co/t/reference
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.listdrop.co/t/releases
- group: start
  title: ''
  type: Login
  url: https://www.listdrop.co/auth?mode=signin
- group: start
  title: ''
  type: SignUp
  url: https://www.listdrop.co/auth
- group: operate
  title: ''
  type: Support
  url: https://www.listdrop.co/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.listdrop.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.listdrop.co/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.listdrop.co/t/security
created: '2026-11-17'
description: ListDrop is a social platform that lets users collect, share, and discover curated lists on topics like books, recipes, travel tips, and favorite restaurants. Users can fork, suggest items, and use AI agents to save or manage lists, fostering community-driven recommendations and personal organization.
image: https://www.listdrop.co/opengraph-image?5003bacd1c398e64
json_schemas:
- name: CreateListRequest
  property_count: 7
  slug: listdrop-co-create-list-request
- name: CreateListResponse
  property_count: 7
  slug: listdrop-co-create-list-response
- name: FeedbackRequest
  property_count: 6
  slug: listdrop-co-feedback-request
- name: PublicList
  property_count: 14
  slug: listdrop-co-public-list
- name: TagHub
  property_count: 6
  slug: listdrop-co-tag-hub
- name: WebhookList
  property_count: 1
  slug: listdrop-co-webhook-list
jsonld:
- class_count: 14
  name: Listdrop Co Context
  property_count: 47
  slug: listdrop-co-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.listdrop.co requiring OAuth.
  name: ListDrop MCP Server
  slug: listdrop-co-mcp-yml
modified: '2026-11-17'
name: ListDrop
nav: Providers
network: true
overview: 'ListDrop publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Discovery API, Feedback API, Lists API, and 2 more. Tagged areas include Social, List, Community, Artificial Intelligence, and Platform.


  The ListDrop catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ListDrop''s developer surface includes authentication, documentation, changelog, signup flow, support, and 21 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: ListDrop API Rules
  rule_count: 71
  severity_counts:
    error: 63
    hint: 0
    info: 2
    warn: 6
  slug: listdrop-co-rules
scopes:
- name: ListDrop Scopes
  scope_count: 2
  slug: listdrop-co-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 15.1
      score: 32.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.97
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 71.5
    developer_ergonomics: 27.3
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.0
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
    score: 32.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/listdrop-co/listdrop-co-2026-12-08T224916.png
security:
- kind: authentication
  name: ListDrop Authentication
  slug: listdrop-co-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: ListDrop Domain Security
  slug: listdrop-co-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: listdrop-co-create-list-with-items
  slug: listdrop-co-create-list-with-items
  url: https://artifacts.apis.io/listdrop-co/skills/listdrop-co-create-list-with-items.md
slug: listdrop-co
tags:
- Social
- List
- Community
- Artificial Intelligence
- Platform
website: https://listdrop.co/
---
