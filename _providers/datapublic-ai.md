---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 84
  human_in_the_loop: 5
  name: DataPublic Agentic Access
  operation_count: 209
  slug: datapublic-ai-agentic-access
  summary_line: 209 operations · 84 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.datapublic.ai
  baseurl_source: declared
  description: 'Versioned REST API under /v1 for search, French legal units (SIREN) and establishments (SIRET), officers, financials, events, relationships, court decisions, legal texts, public contracts and dataset '
  name: DataPublic API
  slug: datapublic-api
- description: 'Remote Streamable HTTP MCP server exposing the same French public company and legal data as the REST API as tools for assistants such as Claude and ChatGPT; authenticated by API key or OAuth 2.1 with '
  name: DataPublic MCP Server
  slug: datapublic-mcp-server
artifact_total: 16
common:
- group: design
  href: https://artifacts.apis.io/datapublic-ai/conventions/datapublic-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/datapublic-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/datapublic-ai/authentication/datapublic-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/datapublic-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/datapublic-ai/agentic-access/datapublic-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/datapublic-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/datapublic-ai/rate-limits/datapublic-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/datapublic-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/datapublic-ai/plans/datapublic-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datapublic-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/datapublic-ai/rules/datapublic-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/datapublic-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/datapublic-ai/json-ld/datapublic-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/datapublic-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/datapublic-ai/vocabulary/datapublic-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/datapublic-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/datapublic-ai/data-model/datapublic-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/datapublic-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/datapublic-ai/errors/datapublic-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/datapublic-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/datapublic-ai/conformance/datapublic-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/datapublic-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/datapublic-ai/llms/datapublic-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datapublic-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/datapublic-ai/well-known/datapublic-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/datapublic-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/datapublic-ai/hosts/datapublic-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datapublic-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/datapublic-ai/vendors/datapublic-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/datapublic-ai-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.datapublic.ai<!--
- group: company
  title: ''
  type: Website
  url: https://datapublic.ai
- group: auth
  href: https://artifacts.apis.io/datapublic-ai/security/datapublic-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datapublic-ai-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://datapublic.ai/api
- group: docs
  title: ''
  type: APIReference
  url: https://api.datapublic.ai/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://datapublic.ai/mentions-legales
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://datapublic.ai/confidentialite
created: '2026-12-18'
description: DataPublic, published by SWITCHLOOP SAS, is a French public company-data platform that aggregates official open registries — INSEE Sirene, BODACC legal notices, published financial statements, public procurement, court decisions, LEGI/KALI legal texts and other government datasets — into one REST API and a remote MCP server, adding entity resolution, relationships between companies and officers, and source/date provenance on every block. The underlying data is public and openly licensed (Licence Ouverte); DataPublic's value is the aggregation, linking and agent-ready access. Anonymous discovery calls and a free trial exist, while full API use is sold as monthly credit plans.
image: https://datapublic.ai/og/datapublic.png
json_schemas:
- name: Columns
  property_count: 5
  slug: datapublic-ai-columns
- name: Watch
  property_count: 5
  slug: datapublic-ai-dp-api-routers-veille-commerciale-watch
- name: OrderRequest
  property_count: 8
  slug: datapublic-ai-order-request
- name: ParcoursQuery
  property_count: 10
  slug: datapublic-ai-parcours-query
- name: QuoteRequest
  property_count: 5
  slug: datapublic-ai-quote-request
- name: Search
  property_count: 5
  slug: datapublic-ai-search
jsonld:
- class_count: 42
  name: Datapublic Ai Context
  property_count: 70
  slug: datapublic-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.datapublic.ai over streamable HTTP requiring OAuth; 36 tools listed.
  name: DataPublic MCP server
  slug: datapublic-mcp-server
modified: '2026-12-18'
name: DataPublic
nav: Providers
network: true
overview: 'DataPublic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Company Data, France, Open Data, Business Registry, and Legal.


  The DataPublic catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DataPublic''s developer surface includes authentication, documentation, API reference, and 19 more developer resources.'
plans:
- name: DataPublic Plans Pricing
  plan_count: 11
  slug: datapublic-ai-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 3
  name: DataPublic Rate Limits
  slug: datapublic-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: DataPublic API Rules
  rule_count: 42
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 5
  slug: datapublic-ai-rules
score:
  band: developing
  composite: 47.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.06
      facet: regulatory
      mean: 13.3
      score: 20.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.45
  coverage:
    artifact_dirs: 21
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 69.1
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: DataPublic Authentication
  slug: datapublic-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: DataPublic Domain Security
  slug: datapublic-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: datapublic-ai
tags:
- Company Data
- France
- Open Data
- Business Registry
- Legal
- Public Procurement
- MCP
- Financial Statements
website: https://datapublic.ai
---
