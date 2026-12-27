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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: ListingRail Agentic Access
  operation_count: 40
  slug: listingrail-com-agentic-access
  summary_line: 40 operations · 10 acting
api_count: 1
apis:
- baseURL: https://grants.listingrail.com
  baseurl_source: declared
  description: REST API for searching and exporting open US federal and SLED grant opportunities from Grants.gov with USAspending.gov award benchmarks, plus saved-search alerts for subscribers.
  name: GrantPulse Federal Grant Alerts API
  slug: grantpulse-federal-grant-alerts-api
- description: Remote streamable-HTTP MCP server exposing grant search, grant details, agency and category listing and closing-soon tools; anonymous free tier, bearer key for subscribers.
  name: GrantPulse MCP Server
  slug: grantpulse-mcp
- description: Bearer-authenticated REST endpoint (GET /api/v1/filings) returning daily US new-business registrations, business licenses and sales-tax permits aggregated from official state and municipal registries,
  name: FilingWire Business Filings API
  slug: filingwire-business-filings-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/listingrail-com/a2a/listingrail-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/listingrail-com-a2a.yml
- group: design
  href: https://artifacts.apis.io/listingrail-com/conventions/listingrail-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/listingrail-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/listingrail-com/authentication/listingrail-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/listingrail-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/listingrail-com/agentic-access/listingrail-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/listingrail-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/listingrail-com/rate-limits/listingrail-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/listingrail-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/listingrail-com/plans/listingrail-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/listingrail-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/listingrail-com/rules/listingrail-com-rules.yml
  title: ''
  type: Spectral
  url: rules/listingrail-com-rules.yml
- group: design
  href: https://artifacts.apis.io/listingrail-com/json-ld/listingrail-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/listingrail-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/listingrail-com/vocabulary/listingrail-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/listingrail-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/listingrail-com/data-model/listingrail-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/listingrail-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/listingrail-com/errors/listingrail-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/listingrail-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/listingrail-com/conformance/listingrail-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/listingrail-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/listingrail-com/llms/listingrail-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/listingrail-com-llms.txt
- group: build
  href: https://artifacts.apis.io/listingrail-com/mcp/listingrail-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/listingrail-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/listingrail-com/mcp/listingrail-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/listingrail-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/listingrail-com/well-known/listingrail-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/listingrail-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/listingrail-com/hosts/listingrail-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/listingrail-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/listingrail-com/security/listingrail-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/listingrail-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://grants.listingrail.com
- group: docs
  title: ''
  type: Documentation
  url: https://grants.listingrail.com/federal-grant-alerts-api
- group: commercial
  title: ''
  type: Pricing
  url: https://grants.listingrail.com/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://grants.listingrail.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://grants.listingrail.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://grants.listingrail.com/support
- group: other
  title: ''
  type: APIsJSON
  url: https://grants.listingrail.com/apis.json
- group: docs
  title: FilingWire Documentation
  type: Documentation
  url: https://filings.listingrail.com/docs
- group: commercial
  title: FilingWire Pricing
  type: Pricing
  url: https://filings.listingrail.com/pricing
- group: commercial
  title: FilingWire Terms
  type: TermsOfService
  url: https://filings.listingrail.com/terms
- group: commercial
  title: FilingWire Privacy
  type: PrivacyPolicy
  url: https://filings.listingrail.com/privacy
- group: build
  title: FilingWire open schema
  type: GitHubRepository
  url: https://github.com/benthepythondev00/filingwire-open-schema
- group: commercial
  href: https://artifacts.apis.io/listingrail-com/plans/listingrail-com-filingwire-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/listingrail-com-filingwire-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/listingrail-com/rate-limits/listingrail-com-filingwire-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/listingrail-com-filingwire-rate-limits.yml
created: '2026-12-16'
description: ListingRail runs two US public-data products on listingrail.com. GrantPulse (grants.listingrail.com) is a searchable directory and REST API of open US federal and SLED grant opportunities, synced daily from Grants.gov and enriched with USAspending.gov award medians, with JSON/CSV exports, saved-search alerts, an OpenAPI 3.1 contract and a remote MCP server. FilingWire (filings.listingrail.com) is a daily feed of US new-business registrations, business licenses and state sales-tax permits aggregated from official state and municipal registries, normalised to an open JSON schema with NAICS codes where published and official source IDs, delivered as CSV, signed webhooks and a bearer-key REST API on its Agency plan.
examples:
- key_count: 18
  name: ListingRail Filingwire Example Filing
  slug: listingrail-com-filingwire-example-filing
- key_count: 5
  name: ListingRail Filingwire Webhook Envelope
  slug: listingrail-com-filingwire-webhook-envelope
image: https://grants.listingrail.com/favicon.ico
json_schemas:
- name: CheckoutStartRequest
  property_count: 13
  slug: listingrail-com-checkout-start-request
- name: US Public-Record Business Filing & Sales-Tax Permit (v1)
  property_count: 18
  slug: listingrail-com-filingwire-filing
- name: LeadCaptureRequest
  property_count: 15
  slug: listingrail-com-lead-capture-request
- name: SavedSearchCreateRequest
  property_count: 8
  slug: listingrail-com-saved-search-create-request
jsonld:
- class_count: 5
  name: Listingrail Com Context
  property_count: 30
  slug: listingrail-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at grants.listingrail.com; 5 tools listed.
  name: GrantPulse MCP server
  slug: grantpulse-mcp-server
modified: '2026-12-18'
name: ListingRail
nav: Providers
network: true
overview: 'ListingRail publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including GrantPulse Federal Grant Alerts API, and 2 more. Tagged areas include Grants, Government, Non-Profit, Alerts, and Usaspending.


  The ListingRail catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ListingRail''s developer surface includes authentication, documentation, pricing, support, and 28 more developer resources.'
plans:
- name: ListingRail Filingwire Plans Pricing
  plan_count: 3
  slug: listingrail-com-filingwire-plans-pricing
- name: ListingRail Plans Pricing
  plan_count: 3
  slug: listingrail-com-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 1
  name: ListingRail Filingwire Rate Limits
  slug: listingrail-com-filingwire-rate-limits
- limit_count: 2
  name: ListingRail Rate Limits
  slug: listingrail-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: ListingRail API Rules
  rule_count: 33
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 2
  slug: listingrail-com-rules
score:
  band: developing
  composite: 46.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.85
      facet: regulatory
      mean: 13.3
      score: 19.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.07
  coverage:
    artifact_dirs: 23
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 66.7
    developer_ergonomics: 25.6
    discoverability: 81.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.1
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
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ListingRail Authentication
  slug: listingrail-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ListingRail Domain Security
  slug: listingrail-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: listingrail-com
tags:
- Grants
- Government
- Non-Profit
- Alerts
- Usaspending
- MCP
- Federal Funding
- Business Filings
- Public Records
website: https://grants.listingrail.com
---
