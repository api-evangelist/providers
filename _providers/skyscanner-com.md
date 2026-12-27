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
- description: Travel search APIs for flights, hotels, car hire, and related data.
  name: Skyscanner Travel APIs
  slug: skyscanner-travel-apis
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/skyscanner-com/security/skyscanner-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/skyscanner-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/skyscanner-com/well-known/skyscanner-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/skyscanner-com-security.txt
- group: agent
  href: https://artifacts.apis.io/skyscanner-com/well-known/skyscanner-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skyscanner-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/skyscanner-com/hosts/skyscanner-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skyscanner-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/skyscanner-com/vendors/skyscanner-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skyscanner-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/skyscanner-com/security/skyscanner-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/skyscanner-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/skyscanner-com/security/skyscanner-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skyscanner-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.skyscanner.com
coverage:
  checked: '2026-12-14'
  detail: Developer docs require JavaScript rendering and block direct OpenAPI spec access.
  evidence:
  - status: 403
    url: https://developers.skyscanner.net/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Skyscanner is a global travel search engine that helps users find and compare flights, hotels, and car rentals. The platform aggregates fare data from airlines, travel agencies, and other providers, offering price comparisons and booking options across a wide range of destinations. Skyscanner’s services are accessible via web and mobile applications, and the company provides APIs for partners to integrate travel search capabilities into their own products.
layout: provider
modified: '2026-12-14'
name: Skyscanner
nav: Providers
network: true
overview: Skyscanner is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 13
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    base: 6.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.81
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Skyscanner Domain Security
  slug: skyscanner-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Skyscanner Vulnerability Disclosure
  slug: skyscanner-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: skyscanner-com
tags:
- Company
website: https://www.skyscanner.com
---
