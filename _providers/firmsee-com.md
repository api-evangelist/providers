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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 30.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Firmsee Agentic Access
  operation_count: 37
  slug: firmsee-com-agentic-access
  summary_line: 37 operations · 1 acting
api_count: 1
apis:
- baseURL: https://firmsee.com/api
  baseurl_source: declared
  description: Look up company records by national registration number and search companies by name, industry and city, with filed financials where available.
  name: Firmsee Companies API
  slug: firmsee-com-companies-api
- baseURL: https://firmsee.com/api
  baseurl_source: declared
  description: Partner endpoint that enriches an Instantly lead with Firmsee company attributes (company fields only).
  name: Firmsee Enrichment API
  slug: firmsee-com-enrichment-api
- baseURL: https://firmsee.com/api
  baseurl_source: declared
  description: Service health check returning status and the running API version, with no authentication required.
  name: Firmsee Meta API
  slug: firmsee-com-meta-api
- baseURL: https://firmsee.com/api
  baseurl_source: declared
  description: Search EU/EEA, UK and Cyprus public tenders and contract awards, with buyers, CPV codes, values and winners.
  name: Firmsee Tenders API
  slug: firmsee-com-tenders-api
artifact_total: 15
common:
- group: design
  href: https://artifacts.apis.io/firmsee-com/conventions/firmsee-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/firmsee-com-conventions.yml
- group: build
  href: https://artifacts.apis.io/firmsee-com/mcp/firmsee-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/firmsee-com-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/firmsee-com/capabilities/firmsee-com-capability-edges.yml
  title: Firmsee Business Capability Map
  type: CapabilityMap
  url: capabilities/firmsee-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/firmsee-com/agentic-access/firmsee-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/firmsee-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/firmsee-com/plans/firmsee-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/firmsee-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/firmsee-com/rules/firmsee-com-rules.yml
  title: ''
  type: Spectral
  url: rules/firmsee-com-rules.yml
- group: design
  href: https://artifacts.apis.io/firmsee-com/json-ld/firmsee-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/firmsee-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/firmsee-com/vocabulary/firmsee-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/firmsee-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/firmsee-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/firmsee-com/data-model/firmsee-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/firmsee-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://firmsee.com/privacy/
- group: design
  href: https://artifacts.apis.io/firmsee-com/errors/firmsee-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/firmsee-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/firmsee-com/conformance/firmsee-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/firmsee-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/firmsee-com/mcp/firmsee-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/firmsee-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/firmsee-com/well-known/firmsee-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/firmsee-com-security.txt
- group: agent
  href: https://artifacts.apis.io/firmsee-com/well-known/firmsee-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/firmsee-com-well-known.yml
- group: auth
  href: https://artifacts.apis.io/firmsee-com/authentication/firmsee-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/firmsee-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/firmsee-com/security/firmsee-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/firmsee-com-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/firmsee-com/hosts/firmsee-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/firmsee-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/firmsee-com/vendors/firmsee-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/firmsee-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/firmsee-com/security/firmsee-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firmsee-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://firmsee.com
- group: commercial
  title: ''
  type: Pricing
  url: https://firmsee.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://firmsee.com/blog/
- group: company
  title: ''
  type: About
  url: https://firmsee.com/about/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://firmsee.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://firmsee.com/terms/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://firmsee.com/api/
- group: docs
  title: ''
  type: Documentation
  url: https://firmsee.com/api/
- group: docs
  title: ''
  type: APIReference
  url: https://firmsee.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://firmsee.com/api/
- group: operate
  title: ''
  type: Support
  url: https://firmsee.com/contact/
created: '2026-11-21'
description: Firmsee (operated by INQEMN LTD, Cyprus; formerly Nordlead at nordlead.pages.dev) is a company-data API and remote MCP server for looking up and verifying companies across the Nordics, the UK and the EU, with further registries in the US, Canada, Australia and Singapore. It returns company profiles by national registration number, filed financials, name and industry search, and EU, UK and Cyprus public tenders and contract awards, plus ready-made CSV and Excel lists, under credit-based plans with a free starter key.
image: https://firmsee.com/og.png
json_schemas:
- name: Company
  property_count: 5
  slug: firmsee-com-company
jsonld:
- class_count: 2
  name: Firmsee Com Context
  property_count: 6
  slug: firmsee-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at firmsee.com requiring an API key.
  name: Firmsee MCP Server
  slug: firmsee-com-mcp-yml
modified: '2026-12-19'
name: Firmsee
nav: Providers
network: true
overview: 'Firmsee publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Companies API, Enrichment API, Meta API, and 1 more. Tagged areas include B2B, Lead Lists, Financial Data, Europe, and Company Data.


  The Firmsee catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Firmsee''s developer surface includes authentication, pricing, engineering blog, documentation, API reference, getting-started guide, support, and 25 more developer resources.'
plans:
- name: Firmsee Plans Pricing
  plan_count: 10
  slug: firmsee-com-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Firmsee Rate Limits
  slug: firmsee-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Firmsee API Rules
  rule_count: 60
  severity_counts:
    error: 52
    hint: 0
    info: 3
    warn: 5
  slug: firmsee-com-rules
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.67
      facet: regulatory
      mean: 15.1
      score: 32.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.59
  coverage:
    artifact_dirs: 27
    catalog_earned: 65.2
    catalog_earned_first_party: 12.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 66.6
    developer_ergonomics: 62.1
    discoverability: 78.3
    operational_transparency: 9.5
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
  previous_composite: 54.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Firmsee Authentication
  slug: firmsee-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Firmsee Domain Security
  slug: firmsee-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Firmsee Vulnerability Disclosure
  slug: firmsee-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: health
  slug: firmsee-com-health
  url: https://artifacts.apis.io/firmsee-com/skills/firmsee-com-health.md
slug: firmsee-com
tags:
- B2B
- Lead Lists
- Financial Data
- Europe
- Company Data
- Public Tenders
- Hiring signals
- Sales Enrichment
- Procurement
- Compliance
- Market Research
website: https://firmsee.com
---
