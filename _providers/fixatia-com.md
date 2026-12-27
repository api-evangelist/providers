---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://mcp.fixatia.com
  baseurl_source: declared
  description: 'Fixatia API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Fixatia API
  slug: fixatia-com-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/fixatia-com/plans/fixatia-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fixatia-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fixatia-com/rules/fixatia-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fixatia-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fixatia-com/json-ld/fixatia-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fixatia-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/fixatia-com/vocabulary/fixatia-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fixatia-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fixatia-com/data-model/fixatia-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fixatia-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/fixatia-com/conformance/fixatia-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fixatia-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fixatia-com/llms/fixatia-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fixatia-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/fixatia-com/mcp/fixatia-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fixatia-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/fixatia-com/hosts/fixatia-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fixatia-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fixatia-com/vendors/fixatia-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fixatia-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fixatia.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fixatia.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://fixatia.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://fixatia.com/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fixatia.com/developers/mcp
- group: auth
  href: https://artifacts.apis.io/fixatia-com/security/fixatia-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fixatia-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fixatia.com/
coverage:
  checked: '2026-11-08'
  detail: Provider documentation pages return 403 for API spec URLs and no OpenAPI spec was discovered.
  evidence:
  - status: 403
    url: https://fixatia.com/developers/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Fixatia is a pan‑European platform that connects international investors with distressed real‑estate auctions across Europe. It aggregates government auction data, calculates green‑renovation ROI, and links buyers with vetted lawyers, mortgage brokers, and contractors. The service supports multiple languages, offers a ROI calculator, and aims to make sustainable property investment accessible and transparent.
json_schemas:
- name: GetApiMcpResponse
  property_count: 4
  slug: fixatia-com-get-api-mcp-response
- name: PostApiMcpRequest
  property_count: 4
  slug: fixatia-com-post-api-mcp-request
- name: PostApiMcpResponse
  property_count: 3
  slug: fixatia-com-post-api-mcp-response
jsonld:
- class_count: 3
  name: Fixatia Com Context
  property_count: 9
  slug: fixatia-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.fixatia.com.
  name: Fixatia MCP Server
  slug: fixatia-com-mcp-yml
modified: '2026-11-08'
name: Fixatia
nav: Providers
network: true
overview: 'Fixatia is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Investment, Green Renovation, European Market, and Property Auctions.


  The Fixatia catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fixatia''s developer surface includes pricing, documentation, and 15 more developer resources.'
plans:
- name: Fixatia Plans Pricing
  plan_count: 3
  slug: fixatia-com-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Fixatia API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: fixatia-com-rules
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 31.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.06
  coverage:
    artifact_dirs: 18
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 23.9
    developer_ergonomics: 18.6
    discoverability: 71.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fixatia-com/fixatia-com-2026-12-08T205729.png
security:
- kind: domain-security
  name: Fixatia Domain Security
  slug: fixatia-com-domain-security
  summary_line: TLSv1.3
slug: fixatia-com
tags:
- Real Estate
- Investment
- Green Renovation
- European Market
- Property Auctions
website: https://fixatia.com/
---
