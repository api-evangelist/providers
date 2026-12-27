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
  band: agent-native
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Quub Agentic Access
  operation_count: 11
  slug: quub-rent-agentic-access
  summary_line: 11 operations · 3 acting
api_count: 1
apis:
- baseURL: https://quub.rent/api/v1
  baseurl_source: declared
  description: The bookings API from Quub — 4 operation(s) for bookings.
  name: Quub Bookings API
  slug: quub-rent-bookings-api
- baseURL: https://quub.rent/api/v1
  baseurl_source: declared
  description: The guides API from Quub — 3 operation(s) for guides.
  name: Quub Guides API
  slug: quub-rent-guides-api
- baseURL: https://quub.rent/api/v1
  baseurl_source: declared
  description: The hotels API from Quub — 2 operation(s) for hotels.
  name: Quub Hotels API
  slug: quub-rent-hotels-api
- baseURL: https://quub.rent/api/v1
  baseurl_source: declared
  description: The keys API from Quub — 1 operation(s) for keys.
  name: Quub Keys API
  slug: quub-rent-keys-api
- baseURL: https://quub.rent/api/v1
  baseurl_source: declared
  description: The status API from Quub — 1 operation(s) for status.
  name: Quub Status API
  slug: quub-rent-status-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/quub-rent/capabilities/quub-rent-capability-edges.yml
  title: Quub Business Capability Map
  type: CapabilityMap
  url: capabilities/quub-rent-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/quub-rent/agentic-access/quub-rent-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quub-rent-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/quub-rent/rules/quub-rent-rules.yml
  title: ''
  type: Spectral
  url: rules/quub-rent-rules.yml
- group: design
  href: https://artifacts.apis.io/quub-rent/json-ld/quub-rent-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/quub-rent-context.jsonld
- group: design
  href: https://artifacts.apis.io/quub-rent/vocabulary/quub-rent-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/quub-rent-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/quub-rent/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/quub-rent/data-model/quub-rent-data-model.yml
  title: ''
  type: DataModel
  url: data-model/quub-rent-data-model.yml
- group: design
  href: https://artifacts.apis.io/quub-rent/conventions/quub-rent-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/quub-rent-conventions.yml
- group: design
  href: https://artifacts.apis.io/quub-rent/conventions/quub-rent-conventions.yml
  title: ''
  type: Conventions
  url: conventions/quub-rent-conventions.yml
- group: design
  href: https://artifacts.apis.io/quub-rent/errors/quub-rent-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/quub-rent-problem-types.yml
- group: design
  href: https://artifacts.apis.io/quub-rent/conformance/quub-rent-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quub-rent-conformance.yml
- group: agent
  href: https://artifacts.apis.io/quub-rent/llms/quub-rent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quub-rent-llms.txt
- group: agent
  href: https://artifacts.apis.io/quub-rent/mcp/quub-rent-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/quub-rent-mcp.yml
- group: agent
  href: https://artifacts.apis.io/quub-rent/well-known/quub-rent-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quub-rent-well-known.yml
- group: other
  href: https://artifacts.apis.io/quub-rent/hosts/quub-rent-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quub-rent-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quub.rent/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quub.rent/privacy
- group: auth
  href: https://artifacts.apis.io/quub-rent/authentication/quub-rent-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quub-rent-authentication.yml
- group: auth
  href: https://artifacts.apis.io/quub-rent/security/quub-rent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quub-rent-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quub.rent/
created: '2026-11-22'
description: Quub is a hospitality platform that lets users compare and book hotels, apartments, and holiday homes worldwide. It provides detailed guides on destinations, including information on tourist taxes, parking, and local amenities across 162 locations. The service aims to simplify travel planning by aggregating listings and offering comprehensive area insights for travelers.
image: https://quub.rent/og-2.png
json_schemas:
- name: Booking
  property_count: 30
  slug: quub-rent-booking
- name: DestinationGuide
  property_count: 18
  slug: quub-rent-destination-guide
- name: HotelResult
  property_count: 10
  slug: quub-rent-hotel-result
- name: PrebookRequest
  property_count: 10
  slug: quub-rent-prebook-request
- name: SearchResult
  property_count: 19
  slug: quub-rent-search-result
- name: TouristTax
  property_count: 6
  slug: quub-rent-tourist-tax
jsonld:
- class_count: 14
  name: Quub Rent Context
  property_count: 103
  slug: quub-rent-context
layout: provider
mcp_servers:
- description: Remote MCP server at quub.rent.
  name: Quub MCP Server
  slug: quub-rent-mcp-yml
modified: '2026-11-22'
name: Quub
nav: Providers
network: true
overview: 'Quub publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Bookings API, Guides API, Hotels API, and 2 more. Tagged areas include Hospitality, Travel, Booking, Hotels, and Apartments.


  The Quub catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Quub''s developer surface includes authentication and 19 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Quub API Rules
  rule_count: 63
  severity_counts:
    error: 58
    hint: 0
    info: 4
    warn: 1
  slug: quub-rent-rules
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.02
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 71.2
    developer_ergonomics: 13.4
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.0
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Quub Authentication
  slug: quub-rent-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Quub Domain Security
  slug: quub-rent-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: quub-rent-bookings-workflow
  slug: quub-rent-bookings-workflow
  url: https://artifacts.apis.io/quub-rent/skills/quub-rent-bookings-workflow.md
slug: quub-rent
tags:
- Hospitality
- Travel
- Booking
- Hotels
- Apartments
website: https://quub.rent/
---
