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
- description: Developer portal offering OpenAPI and MCP Server information, but no machine-readable spec found.
  name: DeyeCloud API
  slug: deyecloud-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/deye/hosts/deye-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deye-hosts.yml
- group: other
  href: https://artifacts.apis.io/deye/vendors/deye-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deye-vendors.yml
- group: auth
  href: https://artifacts.apis.io/deye/security/deye-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deye-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.deyecloud.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eu1.deyecloud.com/EU-TermsOfService-en.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eu1.deyecloud.com/EU-PrivacyPolicy-en.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.deyecloud.com/
coverage:
  checked: '2026-11-17'
  detail: Developer portal renders a JavaScript shell with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://developer.deyecloud.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: Deye Cloud provides a cloud platform for managing and monitoring solar energy solutions. The website emphasizes security and privacy, offering terms of service and privacy policy pages. It includes a developer portal, product downloads, and contact information. The service targets users of solar technology, offering tools and resources for integration and management.
layout: provider
modified: '2026-11-16'
name: Deye Cloud
nav: Providers
network: true
overview: Deye Cloud is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Developer Portal, Cloud Services, Privacy, Security, and Login.
random_paper: 23
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 8.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.61
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 7.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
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
screenshot: https://apis.io/screenshots/deye/deye-2026-12-08T202229.png
security:
- kind: domain-security
  name: Deye Cloud Domain Security
  slug: deye-domain-security
  summary_line: TLSv1.3 · HSTS
slug: deye
tags:
- Developer Portal
- Cloud Services
- Privacy
- Security
- Login
website: https://www.deyecloud.com/
---
