---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Riften Agentic Access
  operation_count: 63
  slug: riften-agentic-access
  summary_line: 63 operations · 2 acting
api_count: 1
apis:
- description: Remote Streamable HTTP Model Context Protocol server exposing read-only tools over the Riften data feeds (ticker exposure, campus dossiers, dark-shell screening, permits, OEM pipeline, weekly diff, su
  name: Riften Data Platform MCP Server
  slug: riften-data-mcp
- description: Riften language model API at api.riften.ai, governed by the Riften Terms of Service and Privacy Policy. A public model list at /v1/models names the hosted models with modalities, context limits and pe
  name: Riften Inference API
  slug: riften-inference-api
- baseURL: https://data.riften.ai
  baseurl_source: declared
  description: Combined global data center site inventory spanning AI campuses and multi-source coverage sites.
  name: Riften All Sites API
  slug: riften-all-sites-api
- baseURL: https://data.riften.ai
  baseurl_source: declared
  description: Audited global AI data center campuses with capacity, construction/energization readiness, grid context, and equity ticker mappings.
  name: Riften Campuses API
  slug: riften-campuses-api
- baseURL: https://data.riften.ai
  baseurl_source: declared
  description: The Data API from Riften, for data.
  name: Riften Data API
  slug: riften-data-api
- baseURL: https://data.riften.ai
  baseurl_source: declared
  description: Publicly traded equity ticker rollups across operators, tenants, utilities, and infrastructure partners.
  name: Riften Equities API
  slug: riften-equities-api
- baseURL: https://data.riften.ai
  baseurl_source: declared
  description: Campus site boundaries, building footprints, and under-construction polygons in GeoJSON (WGS-84 / EPSG:4326).
  name: Riften Geospatial API
  slug: riften-geospatial-api
- baseURL: https://data.riften.ai
  baseurl_source: declared
  description: Planned utility-scale generation units from EIA-860M spatially matched to nearby AI campuses.
  name: Riften Grid & Generation API
  slug: riften-grid-generation-api
- baseURL: https://data.riften.ai
  baseurl_source: declared
  description: The Grid & Pricing API from Riften, for grid & pricing.
  name: Riften Grid & Pricing API
  slug: riften-grid-pricing-api
- baseURL: https://data.riften.ai
  baseurl_source: declared
  description: The Mcp API from Riften, for mcp.
  name: Riften MCP API
  slug: riften-mcp-api
- baseURL: https://data.riften.ai
  baseurl_source: declared
  description: Machine-readable dataset catalog, release changelog, and OpenAPI 3.1 specification.
  name: Riften Metadata & Discovery API
  slug: riften-metadata-discovery-api
- baseURL: https://data.riften.ai
  baseurl_source: declared
  description: Local moratoriums, zoning ordinances, opposition actions, and 2026 air-permit and interconnection filings.
  name: Riften Permitting & Regulatory API
  slug: riften-permitting-regulatory-api
- baseURL: https://data.riften.ai
  baseurl_source: declared
  description: The Satellite Signals API from Riften, for satellite signals.
  name: Riften Satellite Signals API
  slug: riften-satellite-signals-api
artifact_total: 29
common:
- group: agent
  href: https://artifacts.apis.io/riften/agentic-access/riften-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/riften-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/riften/rate-limits/riften-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/riften-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/riften/plans/riften-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/riften-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/riften/rules/riften-rules.yml
  title: ''
  type: Spectral
  url: rules/riften-rules.yml
- group: design
  href: https://artifacts.apis.io/riften/json-ld/riften-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/riften-context.jsonld
- group: design
  href: https://artifacts.apis.io/riften/vocabulary/riften-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/riften-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/riften/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/riften/data-model/riften-data-model.yml
  title: ''
  type: DataModel
  url: data-model/riften-data-model.yml
- group: operate
  href: https://artifacts.apis.io/riften/changelog/riften-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/riften-changelog.yml
- group: design
  href: https://artifacts.apis.io/riften/conventions/riften-conventions.yml
  title: ''
  type: Conventions
  url: conventions/riften-conventions.yml
- group: start
  href: https://artifacts.apis.io/riften/sandbox/riften-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/riften-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/riften/security/riften-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/riften-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/riften/lifecycle/riften-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/riften-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/riften/errors/riften-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/riften-problem-types.yml
- group: design
  href: https://artifacts.apis.io/riften/conformance/riften-conformance.yml
  title: ''
  type: Conformance
  url: conformance/riften-conformance.yml
- group: agent
  href: https://artifacts.apis.io/riften/llms/riften-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/riften-llms.txt
- group: agent
  href: https://artifacts.apis.io/riften/llms/riften-site-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/riften-site-llms.txt
- group: build
  href: https://artifacts.apis.io/riften/mcp/riften-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/riften-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/riften/well-known/riften-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/riften-security.txt
- group: agent
  href: https://artifacts.apis.io/riften/well-known/riften-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/riften-well-known.yml
- group: other
  href: https://artifacts.apis.io/riften/hosts/riften-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/riften-hosts.yml
- group: other
  href: https://artifacts.apis.io/riften/vendors/riften-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/riften-vendors.yml
- group: auth
  href: https://artifacts.apis.io/riften/authentication/riften-authentication.yml
  title: ''
  type: Authentication
  url: authentication/riften-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://riften.ai
- group: company
  title: ''
  type: About
  url: https://riften.ai/about/
- group: other
  title: ''
  type: X-Research
  url: https://riften.ai/research/
- group: company
  title: ''
  type: Careers
  url: https://riften.ai/careers/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://riften.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://riften.ai/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.riften.ai
- group: docs
  title: ''
  type: Documentation
  url: https://data.riften.ai/docs
- group: start
  title: ''
  type: Login
  url: https://app.riften.ai/login
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/riftenai/
- group: other
  title: ''
  type: X-YCombinator
  url: https://www.ycombinator.com/companies/riften
- group: auth
  href: https://artifacts.apis.io/riften/security/riften-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/riften-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/riften/security/riften-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/riften-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://riften.ai/privacy/
created: '2026-12-23'
description: 'Riften Inc. is a Delaware-incorporated, Y Combinator-backed independent research lab that studies how language models learn and publishes its findings. It offers business customers a dashboard and APIs, including an inference API at api.riften.ai with a public model list, and Riften Data & Intelligence (data.riften.ai): point-in-time JSON, CSV and GeoJSON feeds on AI data center campuses, public equity exposure, power and permitting, served over a REST API with an OpenAPI 3.1 contract and a remote MCP server.'
image: https://riften.ai/assets/brand/social-card.png
json_schemas:
- name: CampusPermitsFeed
  property_count: 0
  slug: riften-campus-permits-feed
- name: CampusesFeed
  property_count: 0
  slug: riften-campuses-feed
- name: CatalogDocument
  property_count: 7
  slug: riften-catalog-document
- name: ChangelogFeed
  property_count: 0
  slug: riften-changelog-feed
- name: PermitsMoratoriumsFeed
  property_count: 0
  slug: riften-permits-moratoriums-feed
- name: TickersFeed
  property_count: 0
  slug: riften-tickers-feed
jsonld:
- class_count: 17
  name: Riften Context
  property_count: 77
  slug: riften-context
layout: provider
mcp_servers:
- description: ''
  name: Riften MCP Server
  slug: mcp
modified: '2026-12-23'
name: Riften
nav: Providers
network: true
overview: 'Riften publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including All Sites API, Campuses API, Data API, and 10 more. Tagged areas include Company, Artificial Intelligence, Language Models, Research, and Data Center.


  The Riften catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Riften''s developer surface includes changelog, sandbox, authentication, documentation, and 33 more developer resources.'
plans:
- name: Riften Plans Pricing
  plan_count: 3
  slug: riften-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 1
  name: Riften Rate Limits
  slug: riften-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Riften API Rules
  rule_count: 60
  severity_counts:
    error: 51
    hint: 0
    info: 4
    warn: 5
  slug: riften-rules
score:
  band: developing
  composite: 54.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 17.9
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.97
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 68.3
    developer_ergonomics: 29.7
    discoverability: 85.0
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Riften Authentication
  slug: riften-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Riften Domain Security
  slug: riften-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Riften Vulnerability Disclosure
  slug: riften-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: riften-fetch-metadata-catalog
  slug: riften-fetch-metadata-catalog
  url: https://artifacts.apis.io/riften/skills/riften-fetch-metadata-catalog.md
slug: riften
tags:
- Company
- Artificial Intelligence
- Language Models
- Research
- Data Center
- Infrastructure Data
- Geospatial
- MCP
website: https://riften.ai
---
