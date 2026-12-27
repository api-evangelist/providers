---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 1
  name: Klinio Agentic Access
  operation_count: 6
  slug: klinio-io-agentic-access
  summary_line: 6 operations · 2 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://klinio.io/api/v1
  baseurl_source: declared
  description: The plan and the credits left.
  name: Klinio Account API
  slug: klinio-io-account-api
- baseURL: https://klinio.io/api/v1
  baseurl_source: declared
  description: Start searches, follow them and read the companies they find.
  name: Klinio Searches API
  slug: klinio-io-searches-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/klinio-io/agentic-access/klinio-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/klinio-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/klinio-io/plans/klinio-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/klinio-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/klinio-io/rules/klinio-io-rules.yml
  title: ''
  type: Spectral
  url: rules/klinio-io-rules.yml
- group: design
  href: https://artifacts.apis.io/klinio-io/json-ld/klinio-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/klinio-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/klinio-io/vocabulary/klinio-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/klinio-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/klinio-io/data-model/klinio-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/klinio-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/klinio-io/errors/klinio-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/klinio-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/klinio-io/conformance/klinio-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/klinio-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/klinio-io/llms/klinio-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/klinio-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/klinio-io/mcp/klinio-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/klinio-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/klinio-io/well-known/klinio-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/klinio-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/klinio-io/hosts/klinio-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/klinio-io-hosts.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://klinio.io/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://klinio.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://klinio.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/klinio-io/authentication/klinio-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/klinio-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/klinio-io/security/klinio-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/klinio-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://klinio.io/
created: '2026-12-25'
description: Klinio (klinio.io) is a lead generation tool that finds business email addresses and phone numbers of companies on Google Maps, Google Search, and Clutch, or from a list of company websites. Users can search by business type and location, or upload a list of websites, and receive CSV exports of contacts. The service offers free credits and paid plans for larger volumes, and includes MX verification of emails.
image: https://klinio.io/og/en/home.png
json_schemas:
- name: Account
  property_count: 5
  slug: klinio-io-account
- name: Results
  property_count: 3
  slug: klinio-io-results
- name: SearchList
  property_count: 3
  slug: klinio-io-search-list
- name: Search
  property_count: 13
  slug: klinio-io-search
- name: StartSearch
  property_count: 6
  slug: klinio-io-start-search
jsonld:
- class_count: 7
  name: Klinio Io Context
  property_count: 31
  slug: klinio-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at klinio.io.
  name: Klinio MCP Server
  slug: klinio-io-mcp-yml
modified: '2026-12-25'
name: Klinio
nav: Providers
network: true
overview: 'Klinio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Account API and Searches API. Tagged areas include Company, Lead Generation, Email-Discovery, Business Intelligence, and Software-as-a-Service.


  The Klinio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Klinio''s developer surface includes pricing, API reference, authentication, and 15 more developer resources.'
plans:
- name: Klinio Plans Pricing
  plan_count: 4
  slug: klinio-io-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Klinio API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: klinio-io-rules
score:
  band: developing
  composite: 41.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.53
  coverage:
    artifact_dirs: 20
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 76.5
    developer_ergonomics: 27.9
    discoverability: 85.0
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Klinio Authentication
  slug: klinio-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Klinio Domain Security
  slug: klinio-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: klinio-io
tags:
- Company
- Lead Generation
- Email-Discovery
- Business Intelligence
- Software-as-a-Service
website: https://klinio.io/
---
