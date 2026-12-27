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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Court Delta Agentic Access
  operation_count: 13
  slug: courtdelta-com-agentic-access
  summary_line: 13 operations · 7 acting
api_count: 1
apis:
- description: Free, read-only, no-auth remote MCP server (registry name com.courtdelta/court-delta) exposing 15 tools for NC case lookup, party/attorney/business search, hearing calendars, judgments, courthouse inf
  name: Court Delta MCP Server
  slug: court-delta-mcp-server
- baseURL: https://app.courtdelta.com
  baseurl_source: declared
  description: The Attorney Cta API from Court Delta — 1 operation(s) for attorney cta.
  name: Court Delta Attorney Cta API
  slug: courtdelta-com-attorney-cta-api
- baseURL: https://app.courtdelta.com
  baseurl_source: declared
  description: The Calendar API from Court Delta — 1 operation(s) for calendar.
  name: Court Delta Calendar API
  slug: courtdelta-com-calendar-api
- baseURL: https://app.courtdelta.com
  baseurl_source: declared
  description: The Case Lookup Public API from Court Delta — 1 operation(s) for case lookup public.
  name: Court Delta Case Lookup Public API
  slug: courtdelta-com-case-lookup-public-api
- baseURL: https://app.courtdelta.com
  baseurl_source: declared
  description: The Case Summary API from Court Delta — 1 operation(s) for case summary.
  name: Court Delta Case Summary API
  slug: courtdelta-com-case-summary-api
- baseURL: https://app.courtdelta.com
  baseurl_source: declared
  description: The Citation Check API from Court Delta — 1 operation(s) for citation check.
  name: Court Delta Citation Check API
  slug: courtdelta-com-citation-check-api
- baseURL: https://app.courtdelta.com
  baseurl_source: declared
  description: The Court Date Lookup API from Court Delta — 1 operation(s) for court date lookup.
  name: Court Delta Court Date Lookup API
  slug: courtdelta-com-court-date-lookup-api
- baseURL: https://app.courtdelta.com
  baseurl_source: declared
  description: The Courthouse Info API from Court Delta — 1 operation(s) for courthouse info.
  name: Court Delta Courthouse Info API
  slug: courtdelta-com-courthouse-info-api
- baseURL: https://app.courtdelta.com
  baseurl_source: declared
  description: The Expunction Options API from Court Delta — 1 operation(s) for expunction options.
  name: Court Delta Expunction Options API
  slug: courtdelta-com-expunction-options-api
- baseURL: https://app.courtdelta.com
  baseurl_source: declared
  description: The License Points API from Court Delta — 1 operation(s) for license points.
  name: Court Delta License Points API
  slug: courtdelta-com-license-points-api
- baseURL: https://app.courtdelta.com
  baseurl_source: declared
  description: The public API from Court Delta — 1 operation(s) for public.
  name: Court Delta Public API
  slug: courtdelta-com-public-api
- baseURL: https://app.courtdelta.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Settings API from Court Delta — 1 operation(s) for settings.
  name: Court Delta Settings API
  slug: courtdelta-com-settings-api
- baseURL: https://app.courtdelta.com
  baseurl_source: declared
  description: The Subscribe API from Court Delta — 2 operation(s) for subscribe.
  name: Court Delta Subscribe API
  slug: courtdelta-com-subscribe-api
artifact_total: 32
common:
- group: other
  href: https://artifacts.apis.io/courtdelta-com/capabilities/courtdelta-com-capability-edges.yml
  title: Court Delta Business Capability Map
  type: CapabilityMap
  url: capabilities/courtdelta-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/courtdelta-com/agentic-access/courtdelta-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/courtdelta-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/courtdelta-com/rate-limits/courtdelta-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/courtdelta-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/courtdelta-com/plans/courtdelta-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/courtdelta-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/courtdelta-com/rules/courtdelta-com-rules.yml
  title: ''
  type: Spectral
  url: rules/courtdelta-com-rules.yml
- group: design
  href: https://artifacts.apis.io/courtdelta-com/json-ld/courtdelta-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/courtdelta-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/courtdelta-com/vocabulary/courtdelta-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/courtdelta-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/courtdelta-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/courtdelta-com/data-model/courtdelta-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/courtdelta-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/courtdelta-com/conventions/courtdelta-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/courtdelta-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/courtdelta-com/errors/courtdelta-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/courtdelta-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/courtdelta-com/conformance/courtdelta-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/courtdelta-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/courtdelta-com/overlays/courtdelta-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/courtdelta-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/courtdelta-com/llms/courtdelta-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/courtdelta-com-llms.txt
- group: build
  href: https://artifacts.apis.io/courtdelta-com/mcp/courtdelta-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/courtdelta-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/courtdelta-com/mcp/courtdelta-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/courtdelta-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/courtdelta-com/well-known/courtdelta-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/courtdelta-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/courtdelta-com/well-known/courtdelta-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/courtdelta-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/courtdelta-com/hosts/courtdelta-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/courtdelta-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/courtdelta-com/vendors/courtdelta-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/courtdelta-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/courtdelta-com/authentication/courtdelta-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/courtdelta-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://courtdelta.com/
- group: docs
  title: ''
  type: Documentation
  url: https://app.courtdelta.com/mcp
- group: company
  title: ''
  type: Blog
  url: https://courtdelta.com/updates/
- group: commercial
  title: ''
  type: Pricing
  url: https://courtdelta.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://courtdelta.com/contact/
- group: operate
  title: ''
  type: FAQ
  url: https://courtdelta.com/faq/
- group: start
  title: ''
  type: Login
  url: https://app.courtdelta.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.courtdelta.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.courtdelta.com/privacy
- group: auth
  href: https://artifacts.apis.io/courtdelta-com/security/courtdelta-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/courtdelta-com-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/courtdelta-com/terms/courtdelta-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/courtdelta-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/courtdelta-com/privacy/courtdelta-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/courtdelta-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/courtdelta-com/eligibility/courtdelta-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/courtdelta-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/courtdelta-com/ai-preferences/courtdelta-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/courtdelta-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/courtdelta-com/data-license/courtdelta-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/courtdelta-com-data-license.yml
created: '2026-11-04'
description: Court Delta is a North Carolina court case tracking service that monitors NC court records and sends real-time email and SMS alerts when hearing dates, case status or court activity change. It offers a free court date lookup and case tracking for the public, an Attorney Portal with enterprise tools for NC attorneys, and a free, read-only, no-auth remote MCP server (https://mcp.courtdelta.com/mcp, listed in the official MCP registry as com.courtdelta/court-delta) that lets AI agents look up NC cases, citations, judgments, hearing dates and courthouse info, search by name and screen court-payment scams.
image: https://courtdelta.com/wp-content/uploads/2026/02/courtdelta-2.png
json_schemas:
- name: Charge
  property_count: 10
  slug: courtdelta-com-charge
- name: Disposition
  property_count: 3
  slug: courtdelta-com-disposition
- name: Hearing
  property_count: 4
  slug: courtdelta-com-hearing
jsonld:
- class_count: 3
  name: Courtdelta Com Context
  property_count: 16
  slug: courtdelta-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.courtdelta.com; 15 tools listed.
  name: Court Delta MCP Server
  slug: court-delta-mcp-server
modified: '2026-11-04'
name: Court Delta
nav: Providers
network: true
overview: 'Court Delta publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Attorney Cta API, Calendar API, Case Lookup Public API, and 10 more. Tagged areas include Company, Legal, Court Records, Case Tracking, and Notification.


  The Court Delta catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Court Delta''s developer surface includes authentication, documentation, engineering blog, pricing, support, FAQ, and 30 more developer resources.'
plans:
- name: Court Delta Plans Pricing
  plan_count: 2
  slug: courtdelta-com-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 6
  name: Court Delta Rate Limits
  slug: courtdelta-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Court Delta API Rules
  rule_count: 59
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 1
  slug: courtdelta-com-rules
score:
  band: developing
  composite: 51.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.73
  coverage:
    artifact_dirs: 34
    catalog_earned: 79.8
    catalog_earned_first_party: 20.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 67.8
    developer_ergonomics: 20.3
    discoverability: 85.0
    operational_transparency: 38.1
  previous_composite: 51.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Court Delta Authentication
  slug: courtdelta-com-authentication
  summary_line: none/apiKey · 4 schemes
- kind: domain-security
  name: Court Delta Domain Security
  slug: courtdelta-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 8
skills:
- name: check-nc-court-date
  slug: check-nc-court-date
- name: is-this-a-court-scam
  slug: is-this-a-court-scam
- name: nc-attorney-hearing-calendar
  slug: nc-attorney-hearing-calendar
- name: nc-courthouse-visit
  slug: nc-courthouse-visit
- name: nc-expunction-options
  slug: nc-expunction-options
- name: nc-license-points
  slug: nc-license-points
- name: nc-traffic-citation-eligibility
  slug: nc-traffic-citation-eligibility
- name: search-nc-court-records
  slug: search-nc-court-records
slug: courtdelta-com
tags:
- Company
- Legal
- Court Records
- Case Tracking
- Notification
- North Carolina
- MCP
website: https://courtdelta.com/
---
