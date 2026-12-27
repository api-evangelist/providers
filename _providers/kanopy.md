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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: KanopyAI provides AI-powered vegetation management and grid inspection tools via a web interface; no public developer documentation or machine‑readable API contract was found.
  name: Kanopy API
  slug: kanopy-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://kanopy-ai.com/security.html
- group: auth
  href: https://artifacts.apis.io/kanopy/well-known/kanopy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kanopy-security.txt
- group: auth
  href: https://artifacts.apis.io/kanopy/well-known/kanopy-kanopy-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kanopy-kanopy-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/kanopy/well-known/kanopy-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kanopy-app-security.txt
- group: agent
  href: https://artifacts.apis.io/kanopy/well-known/kanopy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kanopy-well-known.yml
- group: other
  href: https://artifacts.apis.io/kanopy/hosts/kanopy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kanopy-hosts.yml
- group: other
  href: https://artifacts.apis.io/kanopy/vendors/kanopy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kanopy-vendors.yml
- group: auth
  href: https://artifacts.apis.io/kanopy/security/kanopy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kanopy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kanopy/security/kanopy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kanopy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kanopy-ai.com/
coverage:
  checked: '2026-12-18'
  detail: No public developer documentation or machine‑readable API contract was found on kanopy-ai.com or its subdomains.
  evidence:
  - status: 200
    url: https://www.kanopy-ai.com
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: KanopyAI provides AI-powered vegetation management and grid inspection tools for utilities. Using computer vision on aerial and drone video, the platform detects overgrown vegetation, assesses line health, and helps operators prioritize maintenance. Founded by Yann and Nicolas Pfitzer, KanopyAI aims to improve grid reliability and safety while reducing manual inspection costs. The service integrates with existing GIS and asset management systems, offering APIs for data retrieval and analysis.
image: https://kanopy-ai.com/favicon.png
layout: provider
modified: '2026-12-17'
name: Kanopy
nav: Providers
network: true
overview: Kanopy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Grid Inspection, Vegetation Management, and Utilities.
random_paper: 18
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 13.2
      score: 10.6
      weight: 0.15
    base: 8.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.64
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 67.9
    operational_transparency: 9.5
  previous_composite: 7.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Kanopy Domain Security
  slug: kanopy-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Kanopy Vulnerability Disclosure
  slug: kanopy-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: kanopy
tags:
- Company
- Artificial Intelligence
- Grid Inspection
- Vegetation Management
- Utilities
website: https://www.kanopy-ai.com/
---
