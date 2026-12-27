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
  band: agent-native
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
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: TaParcelle Agentic Access
  operation_count: 11
  slug: taparcelle-ca-agentic-access
  summary_line: 11 operations
api_count: 1
apis:
- baseURL: https://mcp.taparcelle.ca
  baseurl_source: declared
  description: The Decisions API from TaParcelle, for decisions.
  name: TaParcelle Decisions API
  slug: taparcelle-ca-decisions-api
- baseURL: https://mcp.taparcelle.ca
  baseurl_source: declared
  description: The Demographics API from TaParcelle, for demographics.
  name: TaParcelle Demographics API
  slug: taparcelle-ca-demographics-api
- baseURL: https://mcp.taparcelle.ca
  baseurl_source: declared
  description: The Documents API from TaParcelle, for documents.
  name: TaParcelle Documents API
  slug: taparcelle-ca-documents-api
- baseURL: https://mcp.taparcelle.ca
  baseurl_source: declared
  description: The Parcels API from TaParcelle, for parcels.
  name: TaParcelle Parcels API
  slug: taparcelle-ca-parcels-api
- baseURL: https://mcp.taparcelle.ca
  baseurl_source: declared
  description: The Search API from TaParcelle, for search.
  name: TaParcelle Search API
  slug: taparcelle-ca-search-api
- baseURL: https://mcp.taparcelle.ca
  baseurl_source: declared
  description: The Sectors API from TaParcelle, for sectors.
  name: TaParcelle Sectors API
  slug: taparcelle-ca-sectors-api
- baseURL: https://mcp.taparcelle.ca
  baseurl_source: declared
  description: The Usage API from TaParcelle, for usage.
  name: TaParcelle Usage API
  slug: taparcelle-ca-usage-api
- baseURL: https://mcp.taparcelle.ca
  baseurl_source: declared
  description: The Zoning API from TaParcelle, for zoning.
  name: TaParcelle Zoning API
  slug: taparcelle-ca-zoning-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/taparcelle-ca/capabilities/taparcelle-ca-capability-edges.yml
  title: TaParcelle Business Capability Map
  type: CapabilityMap
  url: capabilities/taparcelle-ca-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/taparcelle-ca/agentic-access/taparcelle-ca-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/taparcelle-ca-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/taparcelle-ca/plans/taparcelle-ca-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/taparcelle-ca-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/taparcelle-ca/rules/taparcelle-ca-rules.yml
  title: ''
  type: Spectral
  url: rules/taparcelle-ca-rules.yml
- group: design
  href: https://artifacts.apis.io/taparcelle-ca/json-ld/taparcelle-ca-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/taparcelle-ca-context.jsonld
- group: design
  href: https://artifacts.apis.io/taparcelle-ca/vocabulary/taparcelle-ca-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/taparcelle-ca-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/taparcelle-ca/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/taparcelle-ca/data-model/taparcelle-ca-data-model.yml
  title: ''
  type: DataModel
  url: data-model/taparcelle-ca-data-model.yml
- group: design
  href: https://artifacts.apis.io/taparcelle-ca/errors/taparcelle-ca-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/taparcelle-ca-problem-types.yml
- group: design
  href: https://artifacts.apis.io/taparcelle-ca/conformance/taparcelle-ca-conformance.yml
  title: ''
  type: Conformance
  url: conformance/taparcelle-ca-conformance.yml
- group: agent
  href: https://artifacts.apis.io/taparcelle-ca/llms/taparcelle-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taparcelle-ca-llms.txt
- group: agent
  href: https://artifacts.apis.io/taparcelle-ca/well-known/taparcelle-ca-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/taparcelle-ca-well-known.yml
- group: other
  href: https://artifacts.apis.io/taparcelle-ca/hosts/taparcelle-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taparcelle-ca-hosts.yml
- group: other
  href: https://artifacts.apis.io/taparcelle-ca/vendors/taparcelle-ca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/taparcelle-ca-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.taparcelle.ca/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.taparcelle.ca/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.taparcelle.ca/en/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.taparcelle.ca/en/news
- group: start
  title: ''
  type: Login
  url: https://taparcelle.ca/login
- group: other
  title: ''
  type: Leadership
  url: https://www.taparcelle.ca/en/team
- group: docs
  title: ''
  type: Documentation
  url: https://taparcelle.ca/guides
- group: auth
  href: https://artifacts.apis.io/taparcelle-ca/authentication/taparcelle-ca-authentication.yml
  title: ''
  type: Authentication
  url: authentication/taparcelle-ca-authentication.yml
- group: auth
  href: https://artifacts.apis.io/taparcelle-ca/security/taparcelle-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taparcelle-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taparcelle.ca/
created: '2026-11-26'
description: TaParcelle is a Quebec‑based platform that aggregates public municipal data, land registry information, zoning, environmental constraints and property sales into an interactive map. Users can obtain detailed property dossiers, evaluate development potential, view zoning regulations, and access municipal council decisions across over 300 municipalities. The service offers API access for reading this data, subscription plans for professional use, and integrates AI assistants like Claude and ChatGPT to answer queries based on the compiled datasets.
image: https://www.taparcelle.ca/social-share.jpg
jsonld:
- class_count: 2
  name: Taparcelle Ca Context
  property_count: 6
  slug: taparcelle-ca-context
layout: provider
modified: '2026-11-26'
name: TaParcelle
nav: Providers
network: true
overview: 'TaParcelle publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Decisions API, Demographics API, Documents API, and 5 more. Tagged areas include Real Estate, Data Aggregation, Quebec, and Property.


  The TaParcelle catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TaParcelle''s developer surface includes pricing, documentation, authentication, and 21 more developer resources.'
plans:
- name: TaParcelle Plans Pricing
  plan_count: 8
  slug: taparcelle-ca-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: TaParcelle API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: taparcelle-ca-rules
score:
  band: developing
  composite: 43.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 42.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.67
  coverage:
    artifact_dirs: 23
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 61.7
    developer_ergonomics: 27.2
    discoverability: 67.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 43.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: TaParcelle Authentication
  slug: taparcelle-ca-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: TaParcelle Domain Security
  slug: taparcelle-ca-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: taparcelle-ca
tags:
- Real Estate
- Data Aggregation
- Quebec
- Property
website: https://taparcelle.ca/
---
