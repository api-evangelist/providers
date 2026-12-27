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
    event_surface_described: verified
    idempotency: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documentation for Trucker Tools providing load tracking and carrier tools.
  name: Trucker Tools API
  slug: trucker-tools-api-2
- baseURL: https://scapi.truckertools.com
  baseurl_source: declared
  description: 'Trucker Tools API as documented publicly: 89 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: Trucker Tools API
  slug: trucker-tools-api
artifact_total: 5
asyncapis:
- description: ''
  name: Trucker Tools Webhooks
  slug: trucker-tools-webhooks
common:
- group: design
  href: https://artifacts.apis.io/trucker-tools/rules/trucker-tools-rules.yml
  title: ''
  type: Spectral
  url: rules/trucker-tools-rules.yml
- group: design
  href: https://artifacts.apis.io/trucker-tools/vocabulary/trucker-tools-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trucker-tools-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/trucker-tools/asyncapi/trucker-tools-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/trucker-tools-webhooks.yml
- group: design
  href: https://artifacts.apis.io/trucker-tools/conformance/trucker-tools-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trucker-tools-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trucker-tools/llms/trucker-tools-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trucker-tools-llms.txt
- group: other
  href: https://artifacts.apis.io/trucker-tools/a2a/trucker-tools-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/trucker-tools-a2a.yml
- group: agent
  href: https://artifacts.apis.io/trucker-tools/well-known/trucker-tools-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trucker-tools-well-known.yml
- group: other
  href: https://artifacts.apis.io/trucker-tools/hosts/trucker-tools-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trucker-tools-hosts.yml
- group: other
  href: https://artifacts.apis.io/trucker-tools/vendors/trucker-tools-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trucker-tools-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.truckertools.com/news/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.truckertools.com/
- group: auth
  href: https://artifacts.apis.io/trucker-tools/security/trucker-tools-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trucker-tools-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.truckertools.com/
- group: company
  title: ''
  type: Blog
  url: https://www.truckertools.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.truckertools.com/terms/
coverage:
  checked: '2026-11-15'
  detail: Developer portal pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://developer.truckertools.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: Trucker Tools provides an all‑in‑one digital suite for real‑time load tracking, freight matching, and carrier tools. Their platform offers load board services for brokers and carriers, cold‑chain tracking, ELD integrations, and a carrier toolkit that helps fleets manage visibility, compliance, and sourcing across a network of over 350k unique motor carriers.
image: https://www.truckertools.com/wp-content/uploads/2024/05/TTLogo.jpg
layout: provider
modified: '2026-11-15'
name: Trucker Tools
nav: Providers
network: true
overview: 'Trucker Tools is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Freight, Load Tracking, and Carrier Tools.


  The Trucker Tools catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Trucker Tools'' developer surface includes engineering blog and 14 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Trucker Tools API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: trucker-tools-rules
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 19.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.1
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 19.7
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trucker Tools Domain Security
  slug: trucker-tools-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trucker-tools
tags:
- Company
- Logistics
- Freight
- Load Tracking
- Carrier Tools
website: https://www.truckertools.com/
---
