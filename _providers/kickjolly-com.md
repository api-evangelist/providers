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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Kickjolly Agentic Access
  operation_count: 6
  slug: kickjolly-com-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://kickjolly.com/api/public
  baseurl_source: declared
  description: Clubs with collected coverage.
  name: Kickjolly Clubs API
  slug: kickjolly-com-clubs-api
- baseURL: https://kickjolly.com/api/public
  baseurl_source: declared
  description: Published football briefs with source attribution and reporting labels.
  name: Kickjolly Stories API
  slug: kickjolly-com-stories-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/kickjolly-com/capabilities/kickjolly-com-capability-edges.yml
  title: Kickjolly Business Capability Map
  type: CapabilityMap
  url: capabilities/kickjolly-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kickjolly-com/agentic-access/kickjolly-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kickjolly-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kickjolly-com/rules/kickjolly-com-rules.yml
  title: ''
  type: Spectral
  url: rules/kickjolly-com-rules.yml
- group: design
  href: https://artifacts.apis.io/kickjolly-com/json-ld/kickjolly-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kickjolly-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/kickjolly-com/vocabulary/kickjolly-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kickjolly-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kickjolly-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kickjolly-com/data-model/kickjolly-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kickjolly-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/kickjolly-com/errors/kickjolly-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kickjolly-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kickjolly-com/conformance/kickjolly-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kickjolly-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kickjolly-com/llms/kickjolly-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kickjolly-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/kickjolly-com/mcp/kickjolly-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kickjolly-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/kickjolly-com/hosts/kickjolly-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kickjolly-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kickjolly-com/vendors/kickjolly-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kickjolly-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://kickjolly.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://kickjolly.com/guides/follow-football-news
- group: auth
  href: https://artifacts.apis.io/kickjolly-com/security/kickjolly-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kickjolly-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kickjolly.com/
- group: company
  title: ''
  type: About
  url: https://kickjolly.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kickjolly.com/privacy
- group: operate
  title: ''
  type: Contact
  url: https://kickjolly.com/contact
- group: other
  title: ''
  type: Developers
  url: https://kickjolly.com/developers
created: '2026-11-13'
description: Kickjolly is a free football website that aggregates club news, matchday updates, transfer rumours and fan‑generated content. It aims to provide a personal, clear and engaging experience for fans, offering stories, fixtures, scores and a community space where users can follow their favourite clubs and participate in discussions.
image: https://kickjolly.com/og.png
json_schemas:
- name: ClubDirectory
  property_count: 1
  slug: kickjolly-com-club-directory
- name: SearchResult
  property_count: 3
  slug: kickjolly-com-search-result
- name: StoryDetail
  property_count: 14
  slug: kickjolly-com-story-detail
jsonld:
- class_count: 8
  name: Kickjolly Com Context
  property_count: 21
  slug: kickjolly-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at kickjolly.com.
  name: Kickjolly MCP Server
  slug: kickjolly-com-mcp-yml
modified: '2026-11-13'
name: Kickjolly
nav: Providers
network: true
overview: 'Kickjolly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Clubs API and Stories API. Tagged areas include Football, News, Community, Sports, and Media.


  The Kickjolly catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kickjolly''s developer surface includes documentation and 20 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Kickjolly API Rules
  rule_count: 54
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 1
  slug: kickjolly-com-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 34.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.69
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 37.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 22.0
    contract_quality: 70.5
    developer_ergonomics: 15.6
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/kickjolly-com/kickjolly-com-2026-12-08T222729.png
security:
- kind: domain-security
  name: Kickjolly Domain Security
  slug: kickjolly-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kickjolly-com
tags:
- Football
- News
- Community
- Sports
- Media
- Company
website: https://kickjolly.com/
---
