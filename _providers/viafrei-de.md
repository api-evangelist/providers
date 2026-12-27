---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://mcp.viafrei.de
  baseurl_source: declared
  description: ViaFrei API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: ViaFrei API
  slug: viafrei-de-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/viafrei-de/capabilities/viafrei-de-capability-edges.yml
  title: ViaFrei Business Capability Map
  type: CapabilityMap
  url: capabilities/viafrei-de-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/viafrei-de/rules/viafrei-de-rules.yml
  title: ''
  type: Spectral
  url: rules/viafrei-de-rules.yml
- group: design
  href: https://artifacts.apis.io/viafrei-de/json-ld/viafrei-de-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/viafrei-de-context.jsonld
- group: design
  href: https://artifacts.apis.io/viafrei-de/vocabulary/viafrei-de-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/viafrei-de-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/viafrei-de/data-model/viafrei-de-data-model.yml
  title: ''
  type: DataModel
  url: data-model/viafrei-de-data-model.yml
- group: auth
  href: https://artifacts.apis.io/viafrei-de/security/viafrei-de-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/viafrei-de-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/viafrei-de/conformance/viafrei-de-conformance.yml
  title: ''
  type: Conformance
  url: conformance/viafrei-de-conformance.yml
- group: agent
  href: https://artifacts.apis.io/viafrei-de/llms/viafrei-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/viafrei-de-llms.txt
- group: agent
  href: https://artifacts.apis.io/viafrei-de/mcp/viafrei-de-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/viafrei-de-mcp.yml
- group: auth
  href: https://artifacts.apis.io/viafrei-de/well-known/viafrei-de-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/viafrei-de-security.txt
- group: auth
  href: https://artifacts.apis.io/viafrei-de/well-known/viafrei-de-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/viafrei-de-mcp-security.txt
- group: agent
  href: https://artifacts.apis.io/viafrei-de/well-known/viafrei-de-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/viafrei-de-well-known.yml
- group: other
  href: https://artifacts.apis.io/viafrei-de/hosts/viafrei-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/viafrei-de-hosts.yml
- group: other
  href: https://artifacts.apis.io/viafrei-de/vendors/viafrei-de-vendors.yml
  title: ''
  type: Vendors
  url: vendors/viafrei-de-vendors.yml
- group: build
  href: https://artifacts.apis.io/viafrei-de/packages/viafrei-de-packages.yml
  title: ''
  type: SDKs
  url: packages/viafrei-de-packages.yml
- group: build
  href: https://artifacts.apis.io/viafrei-de/packages/viafrei-de-packages.yml
  title: ''
  type: Packages
  url: packages/viafrei-de-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://viafrei.de/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://viafrei.de/datenschutz
- group: company
  title: ''
  type: Newsroom
  url: https://viafrei.de/de/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://viafrei.de/de/developers
- group: docs
  title: ''
  type: Documentation
  url: https://dev.viafrei.de/
- group: auth
  href: https://artifacts.apis.io/viafrei-de/security/viafrei-de-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/viafrei-de-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/viafrei-de/security/viafrei-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viafrei-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://viafrei.de/
- group: other
  title: ''
  type: x-coverage
  url: https://viafrei.de/
created: '2026-11-28'
description: ViaFrei provides a German real‑time mobility context platform that aggregates transport data such as train and bus schedules, traffic conditions, fuel stations, charging points, parking availability and weather. The service offers an MCP endpoint without API keys or sign‑up, enabling AI assistants like Claude, ChatGPT, GitHub Copilot and others to query live mobility information across Germany. Data sources include Deutsche Bahn, Autobahn GmbH, DELFI e.V., and various regional transport operators, all under open licences (CC BY, CC0). ViaFrei aims to give developers and AI models up‑to‑date situational awareness for journeys and logistics.
image: https://viafrei.de/og.png
json_schemas:
- name: PostMcpRequest
  property_count: 4
  slug: viafrei-de-post-mcp-request
- name: PostMcpResponse
  property_count: 2
  slug: viafrei-de-post-mcp-response
- name: PostOffersOfferidResponse
  property_count: 2
  slug: viafrei-de-post-offers-offerid-response
jsonld:
- class_count: 3
  name: Viafrei De Context
  property_count: 6
  slug: viafrei-de-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.viafrei.de.
  name: ViaFrei MCP Server
  slug: viafrei-de-mcp-yml
modified: '2026-11-28'
name: ViaFrei
nav: Providers
network: true
overview: 'ViaFrei is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Mobility, Real-Time Data, Transportation, Open Data, and AI Integration.


  The ViaFrei catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ViaFrei''s developer surface includes documentation and 24 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: ViaFrei API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: viafrei-de-rules
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 13.3
      score: 23.1
      weight: 0.15
    base: 24.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.33
  coverage:
    artifact_dirs: 19
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 22.6
    developer_ergonomics: 16.3
    discoverability: 86.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ViaFrei Domain Security
  slug: viafrei-de-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: ViaFrei Vulnerability Disclosure
  slug: viafrei-de-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: viafrei-de
tags:
- Mobility
- Real-Time Data
- Transportation
- Open Data
- AI Integration
website: https://viafrei.de/
---
