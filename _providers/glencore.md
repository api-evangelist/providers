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
- description: Glencore provides a developer portal but no public machine‑readable API specifications were discovered.
  name: Glencore API
  slug: glencore-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://www.glencore.com/service/report-vulnerability
- group: auth
  href: https://artifacts.apis.io/glencore/well-known/glencore-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/glencore-security.txt
- group: agent
  href: https://artifacts.apis.io/glencore/well-known/glencore-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/glencore-well-known.yml
- group: other
  href: https://artifacts.apis.io/glencore/hosts/glencore-hosts.yml
  title: ''
  type: Hosts
  url: hosts/glencore-hosts.yml
- group: other
  href: https://artifacts.apis.io/glencore/vendors/glencore-vendors.yml
  title: ''
  type: Vendors
  url: vendors/glencore-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.glencore.com/terms/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.glencore.com/terms/privacy-notice
- group: company
  title: ''
  type: Newsroom
  url: https://www.glencore.com/media-and-insights/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.glencore.com/
- group: auth
  href: https://artifacts.apis.io/glencore/security/glencore-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/glencore-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/glencore/security/glencore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glencore-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.glencore.com/
coverage:
  checked: '2026-11-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract files were found on discovered hosts.
  evidence:
  - status: no-response
    url: https://api.glencore.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Glencore is a leading integrated producer and marketer of commodities, operating across the mining, energy, and agricultural sectors. The company responsibly sources raw materials that power everyday life, from metals and minerals to oil and gas, while focusing on sustainability, ethical practices, and community development worldwide. Its extensive global operations span extraction, processing, logistics, and trading, delivering value to customers and stakeholders through innovative solutions and transparent governance.
image: https://www.glencore.com/.resources/gc/webresources/img/Glencore_logo.svg
layout: provider
modified: '2026-11-10'
name: Glencore
nav: Providers
network: true
overview: Glencore is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mining, Commodities, Global Trade, and Sustainability.
random_paper: 7
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 13.2
      score: 19.4
      weight: 0.15
    base: 13.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.39
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 69.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 19.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/glencore/glencore-2026-12-08T212452.png
security:
- kind: domain-security
  name: Glencore Domain Security
  slug: glencore-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Glencore Vulnerability Disclosure
  slug: glencore-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: glencore
tags:
- Company
- Mining
- Commodities
- Global Trade
- Sustainability
- Energy
website: https://www.glencore.com/
---
