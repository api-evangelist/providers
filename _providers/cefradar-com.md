---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CEF Radar Agentic Access
  operation_count: 14
  slug: cefradar-com-agentic-access
  summary_line: 14 operations
api_count: 1
apis:
- baseURL: https://cefradar.com
  baseurl_source: declared
  description: Your own key's plan and budget (the only call that needs a key).
  name: CEF Radar Account API
  slug: cefradar-com-account-api
- baseURL: https://cefradar.com
  baseurl_source: declared
  conformant_ops: 0
  description: Dated announcements a holder may need to act on, with the date to act by.
  name: CEF Radar Events API
  slug: cefradar-com-events-api
- baseURL: https://cefradar.com
  baseurl_source: declared
  conformant_ops: 0
  description: 'U.S. closed-end funds: the list, one fund, its facts, holdings and announcements.'
  name: CEF Radar Funds API
  slug: cefradar-com-funds-api
- baseURL: https://cefradar.com
  baseurl_source: declared
  conformant_ops: 0
  description: The large investors who file notices about owning 5% or more of a fund, and those notices.
  name: CEF Radar Investors API
  slug: cefradar-com-investors-api
- baseURL: https://cefradar.com
  baseurl_source: declared
  conformant_ops: 0
  description: Search-box suggestions and 'which funds hold X'.
  name: CEF Radar Search API
  slug: cefradar-com-search-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/cefradar-com/capabilities/cefradar-com-capability-edges.yml
  title: CEF Radar Business Capability Map
  type: CapabilityMap
  url: capabilities/cefradar-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cefradar-com/agentic-access/cefradar-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cefradar-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/cefradar-com/rules/cefradar-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cefradar-com-rules.yml
- group: design
  href: https://artifacts.apis.io/cefradar-com/json-ld/cefradar-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cefradar-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/cefradar-com/vocabulary/cefradar-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cefradar-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cefradar-com/data-model/cefradar-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cefradar-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/cefradar-com/errors/cefradar-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cefradar-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cefradar-com/conformance/cefradar-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cefradar-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cefradar-com/llms/cefradar-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cefradar-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/cefradar-com/mcp/cefradar-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cefradar-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cefradar-com/well-known/cefradar-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cefradar-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cefradar-com/hosts/cefradar-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cefradar-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cefradar-com/vendors/cefradar-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cefradar-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cefradar.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cefradar.com/privacy
- group: auth
  href: https://artifacts.apis.io/cefradar-com/security/cefradar-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cefradar-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cefradar.com/
- group: commercial
  href: https://artifacts.apis.io/cefradar-com/terms/cefradar-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cefradar-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cefradar-com/privacy/cefradar-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cefradar-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cefradar-com/eligibility/cefradar-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cefradar-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cefradar-com/ai-preferences/cefradar-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cefradar-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cefradar-com/data-license/cefradar-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cefradar-com-data-license.yml
created: '2026-11-04'
description: CEF Radar provides plain‑words analysis of closed‑end fund activity. Users can enter a fund ticker or name to see if large investors are pushing for changes, whether the fund has announced buy‑backs, votes, or closures, and get explanations of filings. The service offers guides on tender offers, proxy votes, activist investors, return of capital, expense ratios, leverage, liquidations, mergers, and term funds, all illustrated with live SEC filing examples.
image: https://cefradar.com/static/og/default.png?v=1789691814
jsonld:
- class_count: 2
  name: Cefradar Com Context
  property_count: 6
  slug: cefradar-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at cefradar.com.
  name: CEF Radar MCP Server
  slug: cefradar-com-mcp-yml
modified: '2026-11-04'
name: CEF Radar
nav: Providers
network: true
overview: 'CEF Radar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Events API, Funds API, and 2 more. Tagged areas include Closed‑end funds, SEC Filings, Investor alerts, Fund Activity, and Buybacks.


  The CEF Radar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: CEF Radar API Rules
  rule_count: 55
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 2
  slug: cefradar-com-rules
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 20.6
      score: 26.1
      weight: 0.15
    base: 36.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.53
  coverage:
    artifact_dirs: 26
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 65.2
    contract_governance: 22.0
    contract_quality: 54.1
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 37.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: CEF Radar Domain Security
  slug: cefradar-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cefradar-com
tags:
- Closed‑end funds
- SEC Filings
- Investor alerts
- Fund Activity
- Buybacks
website: https://cefradar.com/
---
