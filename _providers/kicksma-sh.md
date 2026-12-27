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
    agent_card: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Kicksmash Agentic Access
  operation_count: 21
  slug: kicksma-sh-agentic-access
  summary_line: 21 operations · 8 acting
api_count: 1
apis:
- baseURL: https://kicksma.sh
  baseurl_source: declared
  description: 'Club pages: booking links, free courts, founding clubs'
  name: Kicksmash Clubs API
  slug: kicksma-sh-clubs-api
- baseURL: https://kicksma.sh
  baseurl_source: declared
  description: 'Listed coaches: free times, becoming a student, booking and cancelling lessons under the coach''s rules'
  name: Kicksmash Coaches API
  slug: kicksma-sh-coaches-api
- baseURL: https://kicksma.sh
  baseurl_source: declared
  description: Crews that play together
  name: Kicksmash Groups API
  slug: kicksma-sh-groups-api
- baseURL: https://kicksma.sh
  baseurl_source: declared
  description: Optional keys for roomier limits and webhooks
  name: Kicksmash Keys API
  slug: kicksma-sh-keys-api
- baseURL: https://kicksma.sh
  baseurl_source: declared
  description: Create, read and join matches and tournaments
  name: Kicksmash Matches API
  slug: kicksma-sh-matches-api
- baseURL: https://kicksma.sh
  baseurl_source: declared
  description: Americano rotations, no data stored
  name: Kicksmash Schedules API
  slug: kicksma-sh-schedules-api
- baseURL: https://kicksma.sh
  baseurl_source: declared
  description: 'Opens that repeat: a tournament series with its rhythm, the next edition to sign up for, the past podiums'
  name: Kicksmash Series API
  slug: kicksma-sh-series-api
- baseURL: https://kicksma.sh
  baseurl_source: declared
  description: Public venue boards
  name: Kicksmash Venues API
  slug: kicksma-sh-venues-api
- baseURL: https://kicksma.sh
  baseurl_source: declared
  description: Signed callbacks on match events
  name: Kicksmash Webhooks API
  slug: kicksma-sh-webhooks-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/kicksma-sh/capabilities/kicksma-sh-capability-edges.yml
  title: Kicksmash Business Capability Map
  type: CapabilityMap
  url: capabilities/kicksma-sh-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kicksma-sh/agentic-access/kicksma-sh-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kicksma-sh-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kicksma-sh/rules/kicksma-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/kicksma-sh-rules.yml
- group: design
  href: https://artifacts.apis.io/kicksma-sh/json-ld/kicksma-sh-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kicksma-sh-context.jsonld
- group: design
  href: https://artifacts.apis.io/kicksma-sh/vocabulary/kicksma-sh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kicksma-sh-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kicksma-sh/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kicksma-sh/data-model/kicksma-sh-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kicksma-sh-data-model.yml
- group: design
  href: https://artifacts.apis.io/kicksma-sh/errors/kicksma-sh-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kicksma-sh-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kicksma-sh/conformance/kicksma-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kicksma-sh-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kicksma-sh/llms/kicksma-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kicksma-sh-llms.txt
- group: agent
  href: https://artifacts.apis.io/kicksma-sh/mcp/kicksma-sh-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kicksma-sh-mcp.yml
- group: other
  href: https://artifacts.apis.io/kicksma-sh/hosts/kicksma-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kicksma-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/kicksma-sh/vendors/kicksma-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kicksma-sh-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kicksma.sh/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kicksma.sh/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://kicksma.sh/developers
- group: auth
  href: https://artifacts.apis.io/kicksma-sh/authentication/kicksma-sh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kicksma-sh-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kicksma-sh/security/kicksma-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kicksma-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kicksma.sh/
created: '2026-11-13'
description: Kicksmash is a mobile-first platform that lets users quickly create and share padel match links via WhatsApp or Telegram. Users can set up a game in seconds, join existing matches, and access features like calendars, reminders, scores, and levels without needing an account or app. The service supports multiple languages and offers a simple, social matchmaking experience for padel enthusiasts.
json_schemas:
- name: Board
  property_count: 6
  slug: kicksma-sh-board
- name: Club
  property_count: 19
  slug: kicksma-sh-club
- name: CreateMatch
  property_count: 25
  slug: kicksma-sh-create-match
- name: Group
  property_count: 14
  slug: kicksma-sh-group
- name: Match
  property_count: 29
  slug: kicksma-sh-match
- name: Series
  property_count: 14
  slug: kicksma-sh-series
jsonld:
- class_count: 16
  name: Kicksma Sh Context
  property_count: 94
  slug: kicksma-sh-context
layout: provider
mcp_servers:
- description: Remote MCP server at kicksma.sh.
  name: Kicksmash MCP Server
  slug: kicksma-sh-mcp-yml
modified: '2026-11-13'
name: Kicksmash
nav: Providers
network: true
overview: 'Kicksmash publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Clubs API, Coaches API, Groups API, and 6 more. Tagged areas include Padel, Sports, Matchmaking, Mobile App, and Social.


  The Kicksmash catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kicksmash''s developer surface includes API reference, authentication, and 17 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Kicksmash API Rules
  rule_count: 57
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 5
  slug: kicksma-sh-rules
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.05
  coverage:
    artifact_dirs: 22
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 68.1
    developer_ergonomics: 24.9
    discoverability: 71.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kicksma-sh/kicksma-sh-2026-12-08T222733.png
security:
- kind: authentication
  name: Kicksmash Authentication
  slug: kicksma-sh-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Kicksmash Domain Security
  slug: kicksma-sh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: create-match
  slug: kicksma-sh-create-match
  url: https://artifacts.apis.io/kicksma-sh/skills/kicksma-sh-create-match.md
slug: kicksma-sh
tags:
- Padel
- Sports
- Matchmaking
- Mobile App
- Social
website: https://kicksma.sh/
---
