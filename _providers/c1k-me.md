---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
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
  score: 51.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 2
  name: c1k.me Agentic Access
  operation_count: 28
  slug: c1k-me-agentic-access
  summary_line: 28 operations · 15 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://c1k.me/api/v1/orgs/{org_id}
  baseurl_source: declared
  description: The calling key, its organization, capabilities and quotas.
  name: c1k.me Account API
  slug: c1k-me-account-api
- baseURL: https://c1k.me/api/v1/orgs/{org_id}
  baseurl_source: declared
  description: Recorded requests per day and dimension, with coverage and estimate labels. Counts are served redirects, not people.
  name: c1k.me Analytics API
  slug: c1k-me-analytics-api
- baseURL: https://c1k.me/api/v1/orgs/{org_id}
  baseurl_source: declared
  description: A bounded change feed for keeping another system in sync.
  name: c1k.me Events API
  slug: c1k-me-events-api
- baseURL: https://c1k.me/api/v1/orgs/{org_id}
  baseurl_source: declared
  description: Chunked link import with validation receipts, and streamed exports of links and analytics.
  name: c1k.me Import and export API
  slug: c1k-me-import-and-export-api
- baseURL: https://c1k.me/api/v1/orgs/{org_id}
  baseurl_source: declared
  description: Service accounts and their REST and MCP keys.
  name: c1k.me Integrations API
  slug: c1k-me-integrations-api
- baseURL: https://c1k.me/api/v1/orgs/{org_id}
  baseurl_source: declared
  description: Create, read, edit, pause, archive and delete short links, one at a time or up to 25 per request.
  name: c1k.me Links API
  slug: c1k-me-links-api
- baseURL: https://c1k.me/api/v1/orgs/{org_id}
  baseurl_source: declared
  description: Invitation links, roles and removal of organization members.
  name: c1k.me Members API
  slug: c1k-me-members-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/c1k-me/agentic-access/c1k-me-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/c1k-me-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/c1k-me/plans/c1k-me-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/c1k-me-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/c1k-me/rules/c1k-me-rules.yml
  title: ''
  type: Spectral
  url: rules/c1k-me-rules.yml
- group: design
  href: https://artifacts.apis.io/c1k-me/json-ld/c1k-me-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/c1k-me-context.jsonld
- group: design
  href: https://artifacts.apis.io/c1k-me/vocabulary/c1k-me-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/c1k-me-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/c1k-me/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/c1k-me/data-model/c1k-me-data-model.yml
  title: ''
  type: DataModel
  url: data-model/c1k-me-data-model.yml
- group: design
  href: https://artifacts.apis.io/c1k-me/conventions/c1k-me-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/c1k-me-conventions.yml
- group: design
  href: https://artifacts.apis.io/c1k-me/conventions/c1k-me-conventions.yml
  title: ''
  type: Conventions
  url: conventions/c1k-me-conventions.yml
- group: design
  href: https://artifacts.apis.io/c1k-me/errors/c1k-me-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/c1k-me-problem-types.yml
- group: design
  href: https://artifacts.apis.io/c1k-me/conformance/c1k-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/c1k-me-conformance.yml
- group: agent
  href: https://artifacts.apis.io/c1k-me/mcp/c1k-me-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/c1k-me-mcp.yml
- group: agent
  href: https://artifacts.apis.io/c1k-me/well-known/c1k-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/c1k-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/c1k-me/hosts/c1k-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/c1k-me-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://c1k.me/status
- group: start
  title: ''
  type: Login
  url: https://c1k.me/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://c1k.me/developers
- group: auth
  href: https://artifacts.apis.io/c1k-me/authentication/c1k-me-authentication.yml
  title: ''
  type: Authentication
  url: authentication/c1k-me-authentication.yml
- group: auth
  href: https://artifacts.apis.io/c1k-me/security/c1k-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/c1k-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://c1k.me
- group: docs
  title: ''
  type: Documentation
  url: https://c1k.me/developers/api
- group: commercial
  title: ''
  type: Pricing
  url: https://c1k.me/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://c1k.me/privacy
- group: build
  title: ''
  type: PostmanCollection
  url: https://c1k.me/c1k.postman_collection.json
created: '2026-11-25'
description: c1k.me is a short link service for developers and small teams, offering a single paid tier at €5 per year per pack. Each pack provides 10 members, 100 active links, and 400 dormant links, with the ability to stack multiple packs for larger organizations. The service publishes clear limits, transparent pricing, and an OpenAPI 3.1 contract for its REST API. It includes a native MCP, detailed documentation, and a public Postman collection, emphasizing honesty and simplicity without hidden free tiers or upsells.
image: https://c1k.me/assets/r-67b2c1f/og.png
json_schemas:
- name: Analytics
  property_count: 12
  slug: c1k-me-analytics
- name: Entitlements
  property_count: 20
  slug: c1k-me-entitlements
- name: ImportRows
  property_count: 0
  slug: c1k-me-import-rows
- name: LinkCreate
  property_count: 11
  slug: c1k-me-link-create
- name: LinkPatch
  property_count: 10
  slug: c1k-me-link-patch
- name: Link
  property_count: 21
  slug: c1k-me-link
jsonld:
- class_count: 19
  name: C1K Me Context
  property_count: 98
  slug: c1k-me-context
layout: provider
mcp_servers:
- description: Remote MCP server at c1k.me requiring OAuth.
  name: c1k.me MCP Server
  slug: c1k-me-mcp-yml
modified: '2026-11-25'
name: c1k.me
nav: Providers
network: true
overview: 'c1k.me publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Analytics API, Events API, and 4 more. Tagged areas include Short Links, Developer Tools, Pricing, OpenAPI, and MCP.


  The c1k.me catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  c1k.me''s developer surface includes authentication, documentation, pricing, and 21 more developer resources.'
plans:
- name: c1k.me Plans Pricing
  plan_count: 1
  slug: c1k-me-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: c1k.me API Rules
  rule_count: 66
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 3
  slug: c1k-me-rules
score:
  band: developing
  composite: 47.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.97
  coverage:
    artifact_dirs: 21
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 79.1
    developer_ergonomics: 36.6
    discoverability: 68.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: c1k.me Authentication
  slug: c1k-me-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: c1k.me Domain Security
  slug: c1k-me-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: c1k-me-import-export
  slug: c1k-me-import-export
  url: https://artifacts.apis.io/c1k-me/skills/c1k-me-import-export.md
- name: c1k-me-invite-and-list-members
  slug: c1k-me-invite-and-list-members
  url: https://artifacts.apis.io/c1k-me/skills/c1k-me-invite-and-list-members.md
slug: c1k-me
tags:
- Short Links
- Developer Tools
- Pricing
- OpenAPI
- MCP
website: https://c1k.me
---
