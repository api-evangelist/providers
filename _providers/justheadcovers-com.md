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
- description: API reference not publicly documented; no OpenAPI spec found.
  name: Just Headcovers API
  slug: just-headcovers
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/justheadcovers-com/security/justheadcovers-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/justheadcovers-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/justheadcovers-com/well-known/justheadcovers-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/justheadcovers-com-security.txt
- group: agent
  href: https://artifacts.apis.io/justheadcovers-com/well-known/justheadcovers-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/justheadcovers-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/justheadcovers-com/hosts/justheadcovers-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/justheadcovers-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/justheadcovers-com/vendors/justheadcovers-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/justheadcovers-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://justheadcovers.com/privacy
- group: auth
  href: https://artifacts.apis.io/justheadcovers-com/security/justheadcovers-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/justheadcovers-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/justheadcovers-com/security/justheadcovers-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/justheadcovers-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://justheadcovers.com/
coverage:
  checked: '2026-11-13'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable spec is publicly available on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.justheadcovers.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Just Headcovers is a discovery layer for golf headcovers, aggregating around 2,500 listings across 55 brands, including tour‑issue, indie makers, and limited drops. The site curates headcovers from small shops and manufacturers, providing direct links to purchase or learn more, with affiliate commissions that do not affect rankings. It aims to centralize the fragmented market, offering fresh drops and comprehensive coverage for enthusiasts. The platform does not sell products directly but redirects to makers, ensuring authenticity and supporting small creators.
image: https://justheadcovers.com/_p/img/uruwf98gj7mh7wiah0yv6vjnx7sn
layout: provider
modified: '2026-11-13'
name: Just Headcovers
nav: Providers
network: true
overview: Just Headcovers is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Golf, E-Commerce, Marketplace, Headcovers, and Community.
random_paper: 38
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 9.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.18
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/justheadcovers-com/justheadcovers-com-2026-12-08T222231.png
security:
- kind: domain-security
  name: Just Headcovers Domain Security
  slug: justheadcovers-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Just Headcovers Vulnerability Disclosure
  slug: justheadcovers-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: justheadcovers-com
tags:
- Golf
- E-Commerce
- Marketplace
- Headcovers
- Community
website: https://justheadcovers.com/
---
