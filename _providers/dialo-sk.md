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
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Dialo Agentic Access
  operation_count: 7
  slug: dialo-sk-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://dialo.sk/api/v1
  baseurl_source: declared
  description: The feed API from Dialo, for feed.
  name: Dialo Feed API
  slug: dialo-sk-feed-api
- baseURL: https://dialo.sk/api/v1
  baseurl_source: declared
  description: The numbers API from Dialo, for numbers.
  name: Dialo Numbers API
  slug: dialo-sk-numbers-api
- baseURL: https://dialo.sk/api/v1
  baseurl_source: declared
  description: The places API from Dialo, for places.
  name: Dialo Places API
  slug: dialo-sk-places-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/dialo-sk/agentic-access/dialo-sk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dialo-sk-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/dialo-sk/rules/dialo-sk-rules.yml
  title: ''
  type: Spectral
  url: rules/dialo-sk-rules.yml
- group: design
  href: https://artifacts.apis.io/dialo-sk/json-ld/dialo-sk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dialo-sk-context.jsonld
- group: design
  href: https://artifacts.apis.io/dialo-sk/vocabulary/dialo-sk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dialo-sk-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dialo-sk/data-model/dialo-sk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dialo-sk-data-model.yml
- group: design
  href: https://artifacts.apis.io/dialo-sk/errors/dialo-sk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dialo-sk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dialo-sk/conformance/dialo-sk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dialo-sk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dialo-sk/llms/dialo-sk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dialo-sk-llms.txt
- group: other
  href: https://artifacts.apis.io/dialo-sk/a2a/dialo-sk-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/dialo-sk-a2a.yml
- group: build
  href: https://artifacts.apis.io/dialo-sk/mcp/dialo-sk-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/dialo-sk-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dialo-sk/mcp/dialo-sk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dialo-sk-mcp.yml
- group: auth
  href: https://artifacts.apis.io/dialo-sk/well-known/dialo-sk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dialo-sk-security.txt
- group: agent
  href: https://artifacts.apis.io/dialo-sk/well-known/dialo-sk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dialo-sk-well-known.yml
- group: other
  href: https://artifacts.apis.io/dialo-sk/hosts/dialo-sk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dialo-sk-hosts.yml
- group: other
  href: https://artifacts.apis.io/dialo-sk/vendors/dialo-sk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dialo-sk-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dialo.sk/developers/terms
- group: auth
  title: ''
  type: Security
  url: https://dialo.sk/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dialo.sk/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://dialo.sk/developers
- group: auth
  href: https://artifacts.apis.io/dialo-sk/security/dialo-sk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dialo-sk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dialo-sk/security/dialo-sk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dialo-sk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dialo.sk
- group: docs
  title: ''
  type: Documentation
  url: https://dialo.sk/developers/api
created: '2026-12-10'
description: Dialo.sk provides a free, read‑only phone number lookup service for Slovakia (+421) and the Czech Republic (+420). Users can enter an unknown telephone number and instantly see community‑submitted information, such as the caller’s name, organization, and any reported experiences. The platform aggregates public registries and crowdsourced reports to help identify spam, telemarketing, or fraudulent calls, all without requiring registration or payment.
json_schemas:
- name: Feed
  property_count: 3
  slug: dialo-sk-feed
- name: Number
  property_count: 10
  slug: dialo-sk-number
- name: PlacePage
  property_count: 7
  slug: dialo-sk-place-page
- name: Place
  property_count: 4
  slug: dialo-sk-place
- name: Reviews
  property_count: 4
  slug: dialo-sk-reviews
jsonld:
- class_count: 9
  name: Dialo Sk Context
  property_count: 38
  slug: dialo-sk-context
layout: provider
mcp_servers:
- description: Remote MCP server at dialo.sk.
  name: Dialo MCP Server
  slug: dialo-sk-mcp-yml
modified: '2026-12-10'
name: Dialo
nav: Providers
network: true
overview: 'Dialo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Feed API, Numbers API, and Places API. Tagged areas include Company, Phone Lookup, Slovakia, Czech Republic, and Community.


  The Dialo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dialo''s developer surface includes API reference, documentation, and 21 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Dialo API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: dialo-sk-rules
score:
  band: developing
  composite: 40.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    base: 38.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.17
  coverage:
    artifact_dirs: 19
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 39.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 66.1
    developer_ergonomics: 16.3
    discoverability: 81.7
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - czech-republic
    - slovakia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.2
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
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Dialo Domain Security
  slug: dialo-sk-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Dialo Vulnerability Disclosure
  slug: dialo-sk-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: dialo-sk
tags:
- Company
- Phone Lookup
- Slovakia
- Czech Republic
- Community
website: https://dialo.sk
---
