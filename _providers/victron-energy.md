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
  band: agent-aware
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://vrmapi.victronenergy.com/v2
  baseurl_source: declared
  description: API for Victron Energy's VRM platform providing system monitoring and management endpoints.
  name: VRM API
  slug: vrm-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/victron-energy/security/victron-energy-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/victron-energy-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/victron-energy/conformance/victron-energy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/victron-energy-conformance.yml
- group: agent
  href: https://artifacts.apis.io/victron-energy/llms/victron-energy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/victron-energy-llms.txt
- group: auth
  href: https://artifacts.apis.io/victron-energy/well-known/victron-energy-victronenergy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/victron-energy-victronenergy-security.txt
- group: auth
  href: https://artifacts.apis.io/victron-energy/well-known/victron-energy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/victron-energy-security.txt
- group: agent
  href: https://artifacts.apis.io/victron-energy/well-known/victron-energy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/victron-energy-well-known.yml
- group: other
  href: https://artifacts.apis.io/victron-energy/hosts/victron-energy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/victron-energy-hosts.yml
- group: build
  href: https://artifacts.apis.io/victron-energy/packages/victron-energy-packages.yml
  title: ''
  type: SDKs
  url: packages/victron-energy-packages.yml
- group: build
  href: https://artifacts.apis.io/victron-energy/packages/victron-energy-packages.yml
  title: ''
  type: Packages
  url: packages/victron-energy-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.victronenergy.com/p/legal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.victronenergy.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.victronenergy.com/press
- group: docs
  title: ''
  type: APIReference
  url: https://vrm-api-docs.victronenergy.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/victronenergy
- group: auth
  href: https://artifacts.apis.io/victron-energy/security/victron-energy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/victron-energy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/victron-energy/security/victron-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/victron-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://victronenergy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.victronenergy.com/support-and-downloads/software
- group: start
  title: ''
  type: GettingStarted
  url: https://www.victronenergy.com/this-is-victron
- group: operate
  title: ''
  type: Support
  url: https://www.victronenergy.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.victronenergy.com/blog
- group: other
  href: https://artifacts.apis.io/victron-energy/privacy/victron-energy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/victron-energy-privacy-policy.yml
created: '2026-10-28'
description: Victron Energy designs and manufactures power conversion and storage solutions for off‑grid, marine, recreational, and professional applications. Their product range includes inverters, battery monitors, solar chargers, and remote monitoring platforms, enabling reliable energy systems worldwide. The company also offers the VRM portal for system monitoring and management, supporting a broad ecosystem of renewable energy installations.
layout: provider
modified: '2026-10-28'
name: Victron Energy (VRM)
nav: Providers
network: true
overview: 'Victron Energy (VRM) is listed with 1 API on the [APIs.io](https://apis.io/) network: VRM API. Tagged areas include Company, Energy, Renewables, Off-Grid, and Monitoring.


  Victron Energy (VRM)''s developer surface includes API reference, documentation, getting-started guide, support, engineering blog, and 17 more developer resources.'
random_paper: 28
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 13.2
      score: 27.0
      weight: 0.15
    base: 33.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.59
  coverage:
    artifact_dirs: 15
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 4.5
    contract_quality: 41.1
    developer_ergonomics: 41.9
    discoverability: 82.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 27.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/victron-energy/victron-energy-2026-11-03T145827.png
security:
- kind: domain-security
  name: Victron Energy (VRM) Domain Security
  slug: victron-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Victron Energy (VRM) Vulnerability Disclosure
  slug: victron-energy-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: victron-energy
tags:
- Company
- Energy
- Renewables
- Off-Grid
- Monitoring
website: https://victronenergy.com/
---
