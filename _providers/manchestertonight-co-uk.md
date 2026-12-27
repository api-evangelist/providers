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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    operation_distinctiveness: na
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
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Manchester Tonight Agentic Access
  operation_count: 1
  slug: manchestertonight-co-uk-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://manchestertonight.co.uk
  baseurl_source: declared
  description: The Listings.json API from Manchester Tonight — 1 operation(s) for listings.json.
  name: Manchester Tonight Listings.json API
  slug: manchestertonight-co-uk-listings-json-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/manchestertonight-co-uk/agentic-access/manchestertonight-co-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/manchestertonight-co-uk-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/manchestertonight-co-uk/rules/manchestertonight-co-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/manchestertonight-co-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/manchestertonight-co-uk/json-ld/manchestertonight-co-uk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/manchestertonight-co-uk-context.jsonld
- group: design
  href: https://artifacts.apis.io/manchestertonight-co-uk/vocabulary/manchestertonight-co-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/manchestertonight-co-uk-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/manchestertonight-co-uk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/manchestertonight-co-uk/data-model/manchestertonight-co-uk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/manchestertonight-co-uk-data-model.yml
- group: design
  href: https://artifacts.apis.io/manchestertonight-co-uk/conformance/manchestertonight-co-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/manchestertonight-co-uk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/manchestertonight-co-uk/llms/manchestertonight-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/manchestertonight-co-uk-llms.txt
- group: agent
  href: https://artifacts.apis.io/manchestertonight-co-uk/mcp/manchestertonight-co-uk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/manchestertonight-co-uk-mcp.yml
- group: agent
  href: https://artifacts.apis.io/manchestertonight-co-uk/well-known/manchestertonight-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/manchestertonight-co-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/manchestertonight-co-uk/hosts/manchestertonight-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/manchestertonight-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/manchestertonight-co-uk/vendors/manchestertonight-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/manchestertonight-co-uk-vendors.yml
- group: auth
  href: https://artifacts.apis.io/manchestertonight-co-uk/security/manchestertonight-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/manchestertonight-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://manchestertonight.co.uk/
- group: operate
  title: ''
  type: Support
  url: https://manchestertonight.co.uk/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://manchestertonight.co.uk/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://manchestertonight.co.uk/terms
- group: docs
  title: ''
  type: APIReference
  url: https://manchestertonight.co.uk/api/openapi.json
created: '2026-11-17'
description: Manchester Tonight is a free, independent guide to regular quizzes, comedy, open mics, live music and happy hours in Manchester, checked every week. It provides listings of events across the city, offering both free and sponsored entries, and aims to help locals and visitors find nightlife options. The site includes an About page describing its mission and a sitemap of event categories.
image: https://manchestertonight.co.uk/og/default.png
json_schemas:
- name: Listing
  property_count: 24
  slug: manchestertonight-co-uk-listing
- name: SeasonalEvent
  property_count: 17
  slug: manchestertonight-co-uk-seasonal-event
jsonld:
- class_count: 2
  name: Manchestertonight Co Uk Context
  property_count: 34
  slug: manchestertonight-co-uk-context
layout: provider
mcp_servers:
- description: Remote MCP server at manchestertonight.co.uk.
  name: Manchester Tonight MCP Server
  slug: manchestertonight-co-uk-mcp-yml
modified: '2026-11-17'
name: Manchester Tonight
nav: Providers
network: true
overview: 'Manchester Tonight publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Listings.json API. Tagged areas include Entertainment, Event, Manchester, Nightlife, and Free Guide.


  The Manchester Tonight catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Manchester Tonight''s developer surface includes support, API reference, and 16 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Manchester Tonight API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: manchestertonight-co-uk-rules
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 34.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.63
  coverage:
    artifact_dirs: 19
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 40.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 56.6
    developer_ergonomics: 13.4
    discoverability: 85.0
    operational_transparency: 0.0
  previous_composite: 34.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/manchestertonight-co-uk/manchestertonight-co-uk-2026-12-08T225905.png
security:
- kind: domain-security
  name: Manchester Tonight Domain Security
  slug: manchestertonight-co-uk-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: getlistings
  slug: manchestertonight-co-uk-getlistings
  url: https://artifacts.apis.io/manchestertonight-co-uk/skills/manchestertonight-co-uk-getlistings.md
slug: manchestertonight-co-uk
tags:
- Entertainment
- Event
- Manchester
- Nightlife
- Free Guide
website: https://manchestertonight.co.uk/
---
