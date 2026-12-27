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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: BridgeStackAPI Agentic Access
  operation_count: 1
  slug: bridgestackapi-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://api.bridgestackapi.com
  baseurl_source: declared
  description: The BridgeStackAPI API API from BridgeStackAPI — 1 operation(s) for bridgestackapi api.
  name: BridgeStackAPI BridgeStackAPI API
  slug: bridgestackapi-bridgestackapi-api-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/bridgestackapi/agentic-access/bridgestackapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bridgestackapi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/bridgestackapi/vocabulary/bridgestackapi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bridgestackapi-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/bridgestackapi/well-known/bridgestackapi-bridgestackapi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bridgestackapi-bridgestackapi-security.txt
- group: agent
  href: https://artifacts.apis.io/bridgestackapi/well-known/bridgestackapi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bridgestackapi-well-known.yml
- group: design
  href: https://artifacts.apis.io/bridgestackapi/rules/bridgestackapi-rules.yml
  title: ''
  type: Spectral
  url: rules/bridgestackapi-rules.yml
- group: auth
  href: https://artifacts.apis.io/bridgestackapi/authentication/bridgestackapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bridgestackapi-authentication.yml
- group: design
  href: https://artifacts.apis.io/bridgestackapi/conformance/bridgestackapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bridgestackapi-conformance.yml
- group: other
  href: https://artifacts.apis.io/bridgestackapi/hosts/bridgestackapi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bridgestackapi-hosts.yml
- group: other
  href: https://artifacts.apis.io/bridgestackapi/vendors/bridgestackapi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bridgestackapi-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://bridgestackapi.statuspage.io/
- group: start
  title: ''
  type: Login
  url: https://www.bridgestackapi.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.bridgestackapi.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.bridgestackapi.com/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.bridgestackapi.com/docs/getting-started/quickstart
- group: auth
  href: https://artifacts.apis.io/bridgestackapi/security/bridgestackapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bridgestackapi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bridgestackapi.com/
created: '2026-10-16'
description: BridgeStackAPI provides a lightweight API gateway that enables per‑client usage control, rate‑limiting, and custom routing without rebuilding the gateway. It offers dashboards, real‑time logs, and integration guides for Node.js, cURL, and Python, helping developers quickly enforce policies and monitor API consumption.
layout: provider
modified: '2026-10-16'
name: BridgeStackAPI
nav: Providers
network: true
overview: 'BridgeStackAPI is listed with 1 API on the [APIs.io](https://apis.io/) network: BridgeStackAPI API. Tagged areas include API Gateway, Usage Control, B2B SaaS, and External APIs.


  The BridgeStackAPI catalog on APIs.io includes 1 Spectral governance ruleset.


  BridgeStackAPI''s developer surface includes authentication, documentation, API reference, getting-started guide, and 12 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: BridgeStackAPI API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: bridgestackapi-rules
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    base: 25.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.05
  coverage:
    artifact_dirs: 17
    catalog_earned: 35.8
    catalog_earned_first_party: 0.0
    catalog_gap: 79.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 14.4
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 23.8
  previous_composite: 26.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/bridgestackapi/bridgestackapi-2026-11-03T122608.png
security:
- kind: authentication
  name: BridgeStackAPI Authentication
  slug: bridgestackapi-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: BridgeStackAPI Domain Security
  slug: bridgestackapi-domain-security
  summary_line: TLSv1.3 · HSTS
slug: bridgestackapi
tags:
- API Gateway
- Usage Control
- B2B SaaS
- External APIs
website: https://bridgestackapi.com/
---
