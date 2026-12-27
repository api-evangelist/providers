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
- description: API documentation is provided via PDF files; no machine‑readable specification is available.
  name: Vision Menu API
  slug: vision-menu-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/vision-menu/conformance/vision-menu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vision-menu-conformance.yml
- group: other
  href: https://artifacts.apis.io/vision-menu/hosts/vision-menu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vision-menu-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://visionmenu.com/docs/Vision%20Dealer%20Solutions%20-%20SOC%202%20Press%20Release.pdf
- group: auth
  href: https://artifacts.apis.io/vision-menu/security/vision-menu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vision-menu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://visionmenu.com/
coverage:
  checked: '2026-11-17'
  detail: Provider documentation is only available as PDF files with no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://visionmenu.com/docs/Vision%20Dealer%20Solutions%20-%20SOC%202%20Press%20Release.pdf
  reason: pdf-only-docs
  state: unreadable
created: '2026-11-16'
description: Vision Menu provides a cloud‑based platform that enables automotive dealerships to create, manage, and present digital vehicle option menus to customers. The service integrates AI‑driven recommendations, product catalogs such as GAP, tire & wheel, maintenance, and vehicle service contracts, and supports remote deal creation, AI menu templates, and detailed reporting. VisionMenu aims to streamline the sales process, improve customer experience, and increase dealership efficiency through a secure, web‑accessible interface and API integrations.
layout: provider
modified: '2026-11-16'
name: Vision Menu
nav: Providers
network: true
overview: 'Vision Menu is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Dealership, Digital Menu, and Artificial Intelligence.


  Vision Menu''s developer surface includes documentation and 4 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.25
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 8.2
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vision Menu Domain Security
  slug: vision-menu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vision-menu
tags:
- Company
- Automotive
- Dealership
- Digital Menu
- Artificial Intelligence
website: https://visionmenu.com/
---
