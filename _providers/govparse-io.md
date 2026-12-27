---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.govparse.io
  baseurl_source: declared
  description: Metered, read-only REST gateway over US federal records (carriers, visa sponsors and wages, government contracts, FDA, SEC insider filings, clinical trials, patents, environmental, labor, mining, avia
  name: ParseData Agent Gateway API
  slug: agent-gateway
- description: Remote streamable-HTTP MCP server exposing the gateway endpoints as tools plus higher-level Parse tools (list_industries, build_parse, get_leads, enrich_contact). tools/list is public; paid tools/call
  name: ParseData Agent Gateway MCP Server
  slug: mcp
artifact_total: 14
common:
- group: build
  href: https://artifacts.apis.io/govparse-io/integrations/govparse-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/govparse-io-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/govparse-io/rate-limits/govparse-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/govparse-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/govparse-io/plans/govparse-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/govparse-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/govparse-io/rules/govparse-io-rules.yml
  title: ''
  type: Spectral
  url: rules/govparse-io-rules.yml
- group: design
  href: https://artifacts.apis.io/govparse-io/json-ld/govparse-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/govparse-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/govparse-io/vocabulary/govparse-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/govparse-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/govparse-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/govparse-io/data-model/govparse-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/govparse-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/govparse-io/conventions/govparse-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/govparse-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/govparse-io/authentication/govparse-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/govparse-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/govparse-io/lifecycle/govparse-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/govparse-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/govparse-io/errors/govparse-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/govparse-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/govparse-io/conformance/govparse-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/govparse-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/govparse-io/mcp/govparse-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/govparse-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/govparse-io/mcp/govparse-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/govparse-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/govparse-io/hosts/govparse-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/govparse-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/govparse-io/vendors/govparse-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/govparse-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://parsedata.io/
- group: auth
  href: https://artifacts.apis.io/govparse-io/security/govparse-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/govparse-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://parsedata.io/data/api/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://parsedata.io/data
- group: commercial
  title: ''
  type: Pricing
  url: https://parsedata.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://parsedata.io/signup
- group: start
  title: ''
  type: Login
  url: https://parsedata.io/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parsedata.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parsedata.io/privacy
- group: other
  title: ''
  type: Email
  url: mailto:hello@govparse.io
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://parsedata.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://parsedata.io/privacy
created: '2026-12-25'
description: ParseData (a data brand of BID Partners LLC, formerly surfaced as Govparse; govparse.io redirects to parsedata.io) turns official US federal records into event-driven sales leads and attested data. Its ParseData / Govparse Agent Gateway at api.govparse.io exposes metered, read-only GET endpoints over FMCSA carriers, DOL OFLC sponsors and wages, SAM.gov and USAspending contracts, FDA approvals, clearances, recalls and warning letters, SEC Form 4 insider activity, ClinicalTrials.gov, USPTO patents, EPA, MSHA, NLRB, FCC, FAA, PHMSA, VA, CMS/HCRIS/PECOS and OFAC sanctions screens. Every response carries a signed _meta provenance attestation; a public catalog describes every endpoint's input schema and price, the same surface is offered as a remote MCP server, and calls can be paid with an API key or per request in USDC via x402.
json_schemas:
- name: GetV1CatalogResponse
  property_count: 10
  slug: govparse-io-get-v1-catalog-response
- name: PostV1TriggersRequest
  property_count: 4
  slug: govparse-io-post-v1-triggers-request
jsonld:
- class_count: 5
  name: Govparse Io Context
  property_count: 24
  slug: govparse-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.govparse.io requiring an API key; 82 tools listed.
  name: ParseData Agent Gateway MCP Server
  slug: govparse-gateway
modified: '2026-12-25'
name: ParseData
nav: Providers
network: true
overview: 'ParseData publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Agent Gateway API, and 1 more. Tagged areas include Company, Government Data, Public Records, Sales Intelligence, and Lead Generation.


  The ParseData catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ParseData''s developer surface includes authentication, documentation, pricing, signup flow, and 25 more developer resources.'
plans:
- name: ParseData Plans Pricing
  plan_count: 8
  slug: govparse-io-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: ParseData Rate Limits
  slug: govparse-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: ParseData API Rules
  rule_count: 56
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 17
  slug: govparse-io-rules
score:
  band: developing
  composite: 43.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.08
      facet: regulatory
      mean: 13.3
      score: 27.2
      weight: 0.15
    base: 41.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.68
  coverage:
    artifact_dirs: 24
    catalog_earned: 80.8
    catalog_earned_first_party: 20.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 50.6
    discoverability: 65.0
    operational_transparency: 19.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ParseData Authentication
  slug: govparse-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: ParseData Domain Security
  slug: govparse-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
skill_count: 3
skills:
- name: govparse-io-drain-enforcement-feed
  slug: govparse-io-drain-enforcement-feed
  url: https://artifacts.apis.io/govparse-io/skills/govparse-io-drain-enforcement-feed.md
- name: govparse-io-screen-counterparty
  slug: govparse-io-screen-counterparty
  url: https://artifacts.apis.io/govparse-io/skills/govparse-io-screen-counterparty.md
- name: govparse-io-vet-motor-carrier
  slug: govparse-io-vet-motor-carrier
  url: https://artifacts.apis.io/govparse-io/skills/govparse-io-vet-motor-carrier.md
slug: govparse-io
tags:
- Company
- Government Data
- Public Records
- Sales Intelligence
- Lead Generation
- MCP
- x402
- Data Feed
- Compliance Screening
website: https://parsedata.io/
---
