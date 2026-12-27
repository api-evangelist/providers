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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: CarbonAI Agentic Access
  operation_count: 19
  slug: carbonai-agentic-access
  summary_line: 19 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.carboncre.ai
  baseurl_source: declared
  description: Commercial rent roll analysis resources
  name: CarbonAI Commercial Rent Rolls API
  slug: carbonai-commercial-rent-rolls-api
- baseURL: https://api.carboncre.ai
  baseurl_source: declared
  description: Deal resources
  name: CarbonAI Deals API
  slug: carbonai-deals-api
- baseURL: https://api.carboncre.ai
  baseurl_source: declared
  description: Lease analysis resources
  name: CarbonAI Leases API
  slug: carbonai-leases-api
- baseURL: https://api.carboncre.ai
  baseurl_source: declared
  description: Loan agreement analysis resources
  name: CarbonAI Loan Agreements API
  slug: carbonai-loan-agreements-api
- baseURL: https://api.carboncre.ai
  baseurl_source: declared
  description: Multi-family rent roll analysis resources
  name: CarbonAI Multi-Family Rent Rolls API
  slug: carbonai-multi-family-rent-rolls-api
- baseURL: https://api.carboncre.ai
  baseurl_source: declared
  description: Operating statement analysis resources
  name: CarbonAI Operating Statements API
  slug: carbonai-operating-statements-api
- baseURL: https://api.carboncre.ai
  baseurl_source: declared
  description: Aggregated activity across workspaces and deals
  name: CarbonAI Usage API
  slug: carbonai-usage-api
- baseURL: https://api.carboncre.ai
  baseurl_source: declared
  description: Workspace resources
  name: CarbonAI Workspaces API
  slug: carbonai-workspaces-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/carbonai/agentic-access/carbonai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/carbonai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/carbonai/rules/carbonai-rules.yml
  title: ''
  type: Spectral
  url: rules/carbonai-rules.yml
- group: design
  href: https://artifacts.apis.io/carbonai/json-ld/carbonai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/carbonai-context.jsonld
- group: design
  href: https://artifacts.apis.io/carbonai/vocabulary/carbonai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/carbonai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/carbonai/data-model/carbonai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/carbonai-data-model.yml
- group: design
  href: https://artifacts.apis.io/carbonai/errors/carbonai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/carbonai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/carbonai/conformance/carbonai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/carbonai-conformance.yml
- group: other
  href: https://artifacts.apis.io/carbonai/hosts/carbonai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/carbonai-hosts.yml
- group: other
  href: https://artifacts.apis.io/carbonai/vendors/carbonai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/carbonai-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://carboncre.ai/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://carboncre.ai/category/press
- group: company
  title: ''
  type: Blog
  url: https://carboncre.ai/blog
- group: auth
  href: https://artifacts.apis.io/carbonai/authentication/carbonai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/carbonai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/carbonai/security/carbonai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carbonai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://carboncre.ai/
created: '2026-12-13'
description: CarbonAI provides AI‑driven agents for commercial real‑estate (CRE) finance teams that automate end‑to‑end lending workflows, including underwriting, due‑diligence document management, asset surveillance, and quarterly reviews. The platform is built by lenders, runs on U.S. infrastructure, and is SOC 2 Type II compliant, delivering validated data traced to source for review by credit committees and regulators.
image: https://cdn.prod.website-files.com/6ab5e3da1a1e76387fdc2da5/6acd389a54c014f74fbd17b0_og-image.jpg
json_schemas:
- name: CreateDealFileResult
  property_count: 7
  slug: carbonai-create-deal-file-result
- name: CreateDealInput
  property_count: 11
  slug: carbonai-create-deal-input
- name: Deal
  property_count: 15
  slug: carbonai-deal
- name: FullDeal
  property_count: 17
  slug: carbonai-full-deal
- name: FullLease
  property_count: 10
  slug: carbonai-full-lease
- name: OperatingStatementAnalysis
  property_count: 10
  slug: carbonai-operating-statement-analysis
jsonld:
- class_count: 47
  name: Carbonai Context
  property_count: 235
  slug: carbonai-context
layout: provider
modified: '2026-12-13'
name: CarbonAI
nav: Providers
network: true
overview: 'CarbonAI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Commercial Rent Rolls API, Deals API, Leases API, and 5 more. Tagged areas include CRE Finance, Underwriting, Due Diligence, Asset Surveillance, and AI Agents.


  The CarbonAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CarbonAI''s developer surface includes engineering blog, authentication, and 13 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: CarbonAI API Rules
  rule_count: 43
  severity_counts:
    error: 36
    hint: 0
    info: 4
    warn: 3
  slug: carbonai-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 16.6
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.38
  coverage:
    artifact_dirs: 18
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 61.6
    developer_ergonomics: 14.0
    discoverability: 67.9
    operational_transparency: 0.0
  previous_composite: 28.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CarbonAI Authentication
  slug: carbonai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: CarbonAI Domain Security
  slug: carbonai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: carbonai
tags:
- CRE Finance
- Underwriting
- Due Diligence
- Asset Surveillance
- AI Agents
- Lending Workflow
- Security
website: https://carboncre.ai/
---
