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
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Bay Area Events Agentic Access
  operation_count: 6
  slug: sfomo-ai-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://sfomo.ai
  baseurl_source: declared
  description: The Data API from Bay Area Events — 4 operation(s) for data.
  name: Bay Area Events Data API
  slug: sfomo-ai-data-api
- baseURL: https://sfomo.ai
  baseurl_source: declared
  description: The Llms.txt API from Bay Area Events — 1 operation(s) for llms.txt.
  name: Bay Area Events Llms.txt API
  slug: sfomo-ai-llms-txt-api
- baseURL: https://sfomo.ai
  baseurl_source: declared
  description: The Status API from Bay Area Events — 1 operation(s) for status.
  name: Bay Area Events Status API
  slug: sfomo-ai-status-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/sfomo-ai/agentic-access/sfomo-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sfomo-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/sfomo-ai/rules/sfomo-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/sfomo-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/sfomo-ai/json-ld/sfomo-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sfomo-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/sfomo-ai/vocabulary/sfomo-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sfomo-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sfomo-ai/data-model/sfomo-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sfomo-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/sfomo-ai/changelog/sfomo-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sfomo-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/sfomo-ai/conformance/sfomo-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sfomo-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sfomo-ai/llms/sfomo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sfomo-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/sfomo-ai/a2a/sfomo-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sfomo-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/sfomo-ai/mcp/sfomo-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sfomo-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sfomo-ai/well-known/sfomo-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sfomo-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/sfomo-ai/hosts/sfomo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sfomo-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/sfomo-ai/vendors/sfomo-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sfomo-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sfomo.ai/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://sfomo.ai/status/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sfomo.ai/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://sfomo.ai/changelog/
- group: auth
  href: https://artifacts.apis.io/sfomo-ai/security/sfomo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sfomo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sfomo.ai/
created: '2026-11-24'
description: Bay Area Events (sfomo.ai) provides a free, comprehensive calendar of events across the San Francisco Bay Area, aggregating listings from sources like Eventbrite, Meetup, city parks, and local venues. The platform offers AI-powered search, map view, and customizable calendars, aiming to help residents discover concerts, festivals, workshops, and community gatherings without ads or account requirements. It emphasizes data accuracy, source transparency, and accessibility, with open APIs for developers to integrate event data into applications.
image: https://sfomo.ai/og.png
json_schemas:
- name: Event
  property_count: 34
  slug: sfomo-ai-event
jsonld:
- class_count: 1
  name: Sfomo Ai Context
  property_count: 34
  slug: sfomo-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at sfomo.ai.
  name: Bay Area Events MCP Server
  slug: sfomo-ai-mcp-yml
modified: '2026-11-24'
name: Bay Area Events
nav: Providers
network: true
overview: 'Bay Area Events publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Data API, Llms.txt API, and Status API. Tagged areas include Event, Bay Area, Calendar, Free, and OpenAPI.


  The Bay Area Events catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bay Area Events'' developer surface includes changelog, API reference, and 17 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Bay Area Events API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: sfomo-ai-rules
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 36.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.25
  coverage:
    artifact_dirs: 19
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 43.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 56.6
    developer_ergonomics: 7.0
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Bay Area Events Domain Security
  slug: sfomo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: sfomo-ai
tags:
- Event
- Bay Area
- Calendar
- Free
- OpenAPI
website: https://sfomo.ai/
---
