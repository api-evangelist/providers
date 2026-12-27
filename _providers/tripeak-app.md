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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Upload API allows sending a FIT file via HTTPS to add workouts to an athlete’s plan.
  name: TriPeak Upload API
  slug: tripeak-upload-api
- baseURL: https://tripeak.app
  baseurl_source: declared
  description: TriPeak API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: TriPeak API
  slug: tripeak-app-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/tripeak-app/capabilities/tripeak-app-capability-edges.yml
  title: TriPeak Business Capability Map
  type: CapabilityMap
  url: capabilities/tripeak-app-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/tripeak-app/rules/tripeak-app-rules.yml
  title: ''
  type: Spectral
  url: rules/tripeak-app-rules.yml
- group: design
  href: https://artifacts.apis.io/tripeak-app/vocabulary/tripeak-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tripeak-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tripeak-app/conformance/tripeak-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tripeak-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tripeak-app/llms/tripeak-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tripeak-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/tripeak-app/mcp/tripeak-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tripeak-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tripeak-app/well-known/tripeak-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tripeak-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/tripeak-app/hosts/tripeak-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tripeak-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/tripeak-app/vendors/tripeak-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tripeak-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tripeak.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tripeak.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://tripeak.app/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://tripeak.app/press
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tripeak.app/developers/upload-api
- group: auth
  href: https://artifacts.apis.io/tripeak-app/security/tripeak-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tripeak-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tripeak.app/
created: '2026-11-27'
description: TriPeak provides AI‑enhanced triathlon coaching software. It scores sessions in Training Stress Score, tracks fitness, fatigue and form, syncs with Garmin and Wahoo, and offers AI‑generated weekly plans via Claude, ChatGPT or Gemini. Coaches can manage athletes, set training philosophies, and athletes can self‑coach with tiered pricing from CHF 15 to CHF 210 per month.
image: https://tripeak.app/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at tripeak.app requiring OAuth.
  name: TriPeak MCP Server
  slug: tripeak-app-mcp-yml
modified: '2026-11-27'
name: TriPeak
nav: Providers
network: true
overview: 'TriPeak is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The TriPeak catalog on APIs.io includes 1 Spectral governance ruleset.


  TriPeak''s developer surface includes pricing and 15 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: TriPeak API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: tripeak-app-rules
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    base: 18.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.77
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.8
    catalog_earned_first_party: 0.0
    catalog_gap: 82.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 9.3
    discoverability: 60.0
    operational_transparency: 0.0
  previous_composite: 19.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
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
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TriPeak Domain Security
  slug: tripeak-app-domain-security
  summary_line: TLSv1.3 · HSTS
slug: tripeak-app
tags:
- Company
website: https://tripeak.app/
---
