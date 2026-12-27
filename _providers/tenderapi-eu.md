---
access_model:
  confidence: high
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
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: tenderapi-eu Agentic Access
  operation_count: 5
  slug: tenderapi-eu-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://api.tenderapi.eu/api/v1
  baseurl_source: declared
  description: The Organisations API from tenderapi-eu — 3 operation(s) for organisations.
  name: tenderapi-eu Organisations API
  phrasing_intents:
  - id: searchOrganisations
    intent: Find buyers and suppliers by name
    question: How do I find a company that bought a tender in a given country?
  - id: getOrganisation
    intent: Get an organisation by id
    question: What happens if I look up an organisation with an old id?
  - id: getOrganisationTenders
    intent: List tenders an organisation is involved in
    question: Which tenders has a company been a buyer or winner of?
  phrasing_ops: 3
  slug: tenderapi-eu-organisations-api
- baseURL: https://api.tenderapi.eu/api/v1
  baseurl_source: declared
  description: The Tenders API from tenderapi-eu — 2 operation(s) for tenders.
  name: tenderapi-eu Tenders API
  phrasing_intents:
  - id: searchTenders
    intent: Search public tenders across Europe
    question: Which public tenders are published in France or Germany?
  - id: getTender
    intent: Get a single tender and its awardees
    question: Who was awarded a specific public tender?
  phrasing_ops: 2
  slug: tenderapi-eu-tenders-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/tenderapi-eu/capabilities/tenderapi-eu-capability-edges.yml
  title: tenderapi-eu Business Capability Map
  type: CapabilityMap
  url: capabilities/tenderapi-eu-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tenderapi-eu/agentic-access/tenderapi-eu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tenderapi-eu-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/tenderapi-eu/rate-limits/tenderapi-eu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tenderapi-eu-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tenderapi-eu/plans/tenderapi-eu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tenderapi-eu-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tenderapi-eu/rules/tenderapi-eu-rules.yml
  title: ''
  type: Spectral
  url: rules/tenderapi-eu-rules.yml
- group: design
  href: https://artifacts.apis.io/tenderapi-eu/json-ld/tenderapi-eu-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tenderapi-eu-context.jsonld
- group: design
  href: https://artifacts.apis.io/tenderapi-eu/vocabulary/tenderapi-eu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tenderapi-eu-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tenderapi-eu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tenderapi-eu/data-model/tenderapi-eu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tenderapi-eu-data-model.yml
- group: design
  href: https://artifacts.apis.io/tenderapi-eu/conventions/tenderapi-eu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tenderapi-eu-conventions.yml
- group: auth
  href: https://artifacts.apis.io/tenderapi-eu/authentication/tenderapi-eu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tenderapi-eu-authentication.yml
- group: design
  href: https://artifacts.apis.io/tenderapi-eu/errors/tenderapi-eu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tenderapi-eu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tenderapi-eu/conformance/tenderapi-eu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tenderapi-eu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tenderapi-eu/llms/tenderapi-eu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tenderapi-eu-llms.txt
- group: build
  href: https://artifacts.apis.io/tenderapi-eu/mcp/tenderapi-eu-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/tenderapi-eu-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tenderapi-eu/mcp/tenderapi-eu-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tenderapi-eu-mcp.yml
- group: other
  href: https://artifacts.apis.io/tenderapi-eu/hosts/tenderapi-eu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tenderapi-eu-hosts.yml
- group: other
  href: https://artifacts.apis.io/tenderapi-eu/vendors/tenderapi-eu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tenderapi-eu-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tenderapi-eu/security/tenderapi-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tenderapi-eu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tenderapi.eu/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dash.tenderapi.eu/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tenderapi.eu/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tenderapi.eu/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tenderapi.eu/getting-started
- group: company
  title: ''
  type: Blog
  url: https://tenderapi.eu/en/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://tenderapi.eu/en/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://dash.tenderapi.eu/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tenderapi.eu/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tenderapi.eu/privacy/
- group: other
  title: ''
  type: Imprint
  url: https://tenderapi.eu/imprint/
- group: commercial
  href: https://artifacts.apis.io/tenderapi-eu/terms/tenderapi-eu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tenderapi-eu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tenderapi-eu/privacy/tenderapi-eu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tenderapi-eu-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tenderapi-eu/eligibility/tenderapi-eu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tenderapi-eu-eligibility.yml
created: '2026-10-31'
description: EU procurement data API for TED and national portals. Query public tender notices from all 27 EU member states with one REST endpoint. Updated daily. The service provides normalized tender data across Europe, accessible via a simple REST API, with free and paid plans, and includes MCP server support for AI assistants.
finops:
- has_sources: true
  method: derived
  name: tenderapi-eu Finops
  primary_unit: subscription
  service_category: ''
  slug: tenderapi-eu-finops
  template: false
image: https://tenderapi.eu/favicon.svg
json_schemas:
- name: OrganisationList
  property_count: 2
  slug: tenderapi-eu-organisation-list
- name: Organisation
  property_count: 3
  slug: tenderapi-eu-organisation
- name: SearchOrganisationsRequest
  property_count: 3
  slug: tenderapi-eu-search-organisations-request
- name: SearchTendersRequest
  property_count: 5
  slug: tenderapi-eu-search-tenders-request
- name: TenderDetail
  property_count: 14
  slug: tenderapi-eu-tender-detail
- name: TenderList
  property_count: 2
  slug: tenderapi-eu-tender-list
jsonld:
- class_count: 10
  name: Tenderapi Eu Context
  property_count: 29
  slug: tenderapi-eu-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.tenderapi.eu requiring an API key.
  name: tenderapi-eu MCP Server
  slug: tenderapi-eu-mcp-yml
modified: '2026-10-31'
name: tenderapi-eu
nav: Providers
network: true
overview: 'tenderapi-eu publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Organisations API and Tenders API. Tagged areas include EU, Procurement, Tenders, and Data.


  The tenderapi-eu catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  tenderapi-eu''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 26 more developer resources.'
plans:
- name: tenderapi-eu Plans Pricing
  plan_count: 3
  slug: tenderapi-eu-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 6
  name: tenderapi-eu Rate Limits
  slug: tenderapi-eu-rate-limits
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: tenderapi-eu API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: tenderapi-eu-rules
score:
  band: strong
  composite: 55.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    base: 54.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.59
  coverage:
    artifact_dirs: 40
    catalog_earned: 84.8
    catalog_earned_first_party: 24.0
    catalog_gap: 30.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 74.1
    developer_ergonomics: 48.1
    discoverability: 66.7
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/tenderapi-eu/tenderapi-eu-2026-11-03T144441.png
security:
- kind: authentication
  name: tenderapi-eu Authentication
  slug: tenderapi-eu-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: tenderapi-eu Domain Security
  slug: tenderapi-eu-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: get-organisation-tenders
  slug: tenderapi-eu-get-organisation-tenders
  url: https://artifacts.apis.io/tenderapi-eu/skills/tenderapi-eu-get-organisation-tenders.md
- name: get-organisation
  slug: tenderapi-eu-get-organisation
  url: https://artifacts.apis.io/tenderapi-eu/skills/tenderapi-eu-get-organisation.md
- name: get-tender
  slug: tenderapi-eu-get-tender
  url: https://artifacts.apis.io/tenderapi-eu/skills/tenderapi-eu-get-tender.md
- name: search-organisations
  slug: tenderapi-eu-search-organisations
  url: https://artifacts.apis.io/tenderapi-eu/skills/tenderapi-eu-search-organisations.md
- name: search-tenders
  slug: tenderapi-eu-search-tenders
  url: https://artifacts.apis.io/tenderapi-eu/skills/tenderapi-eu-search-tenders.md
slug: tenderapi-eu
tags:
- EU
- Procurement
- Tenders
- Data
website: https://tenderapi.eu/
---
