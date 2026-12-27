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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: partial
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: TexasTaxAPI Agentic Access
  operation_count: 4
  slug: texastaxapi-com-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://api.texastaxapi.com/v1
  baseurl_source: declared
  description: The free county read from the catalog.
  name: TexasTaxAPI Counties API
  slug: texastaxapi-com-counties-api
- baseURL: https://api.texastaxapi.com/v1
  baseurl_source: declared
  description: The billable lookup, by address or by parcel id.
  name: TexasTaxAPI Lookup API
  slug: texastaxapi-com-lookup-api
- baseURL: https://api.texastaxapi.com/v1
  baseurl_source: declared
  description: 'This API''s own description: the OpenAPI document.'
  name: TexasTaxAPI Meta API
  slug: texastaxapi-com-meta-api
- baseURL: https://api.texastaxapi.com/v1
  baseurl_source: declared
  description: The owner-name search, billed per page with candidates.
  name: TexasTaxAPI Parcels API
  slug: texastaxapi-com-parcels-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/texastaxapi-com/agentic-access/texastaxapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/texastaxapi-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/texastaxapi-com/plans/texastaxapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/texastaxapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/texastaxapi-com/rules/texastaxapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/texastaxapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/texastaxapi-com/json-ld/texastaxapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/texastaxapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/texastaxapi-com/vocabulary/texastaxapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/texastaxapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/texastaxapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/texastaxapi-com/data-model/texastaxapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/texastaxapi-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/texastaxapi-com/changelog/texastaxapi-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/texastaxapi-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/texastaxapi-com/authentication/texastaxapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/texastaxapi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/texastaxapi-com/errors/texastaxapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/texastaxapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/texastaxapi-com/conformance/texastaxapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/texastaxapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/texastaxapi-com/llms/texastaxapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/texastaxapi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/texastaxapi-com/mcp/texastaxapi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/texastaxapi-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/texastaxapi-com/well-known/texastaxapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/texastaxapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/texastaxapi-com/hosts/texastaxapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/texastaxapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/texastaxapi-com/vendors/texastaxapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/texastaxapi-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://texastaxapi.com/docs/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://texastaxapi.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/texastaxapi-com/security/texastaxapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/texastaxapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://texastaxapi.com
- group: docs
  title: ''
  type: Documentation
  url: https://texastaxapi.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.texastaxapi.com/v1/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://texastaxapi.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://texastaxapi.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://texastaxapi.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://texastaxapi.com/terms
- group: operate
  title: ''
  type: Support
  url: https://texastaxapi.com/account/login
created: '2026-12-10'
description: TexasTaxAPI provides a free, no‑sign‑up service to look up Texas property tax information by address. It returns every taxing unit listed by the county, including Municipal Utility Districts (MUDs) and Emergency Services Districts (ESDs), with associated rates, tax year, and source data. The platform aggregates official county data to help developers and users quickly access property tax details for any Texas location.
image: https://texastaxapi.com/og/site.png
json_schemas:
- name: CountyResponse
  property_count: 2
  slug: texastaxapi-com-county-response
- name: LookupResponse
  property_count: 9
  slug: texastaxapi-com-lookup-response
- name: OpenApiDocument
  property_count: 0
  slug: texastaxapi-com-open-api-document
- name: OwnerPage
  property_count: 5
  slug: texastaxapi-com-owner-page
jsonld:
- class_count: 40
  name: Texastaxapi Com Context
  property_count: 91
  slug: texastaxapi-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.texastaxapi.com.
  name: TexasTaxAPI MCP Server
  slug: texastaxapi-com-mcp-yml
modified: '2026-12-10'
name: TexasTaxAPI
nav: Providers
network: true
overview: 'TexasTaxAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Counties API, Lookup API, Meta API, and 1 more. Tagged areas include Company, Tax, Property, and Texas.


  The TexasTaxAPI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TexasTaxAPI''s developer surface includes changelog, authentication, getting-started guide, documentation, API reference, pricing, engineering blog, and 20 more developer resources.'
plans:
- name: TexasTaxAPI Plans Pricing
  plan_count: 5
  slug: texastaxapi-com-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: TexasTaxAPI API Rules
  rule_count: 56
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 3
  slug: texastaxapi-com-rules
score:
  band: developing
  composite: 51.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 50.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.0
  coverage:
    artifact_dirs: 24
    catalog_earned: 66.2
    catalog_earned_first_party: 12.0
    catalog_gap: 48.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 73.0
    developer_ergonomics: 48.3
    discoverability: 76.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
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
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: TexasTaxAPI Authentication
  slug: texastaxapi-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TexasTaxAPI Domain Security
  slug: texastaxapi-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: lookup-address
  slug: texastaxapi-com-lookup-skill
  url: https://artifacts.apis.io/texastaxapi-com/skills/texastaxapi-com-lookup-skill.md
slug: texastaxapi-com
tags:
- Company
- Tax
- Property
- Texas
website: https://texastaxapi.com
---
