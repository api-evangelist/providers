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
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Wullup services (details not publicly documented)
  name: Wullup API
  slug: wullup-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/wullup-com/security/wullup-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/wullup-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/wullup-com/llms/wullup-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wullup-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/wullup-com/well-known/wullup-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wullup-com-security.txt
- group: agent
  href: https://artifacts.apis.io/wullup-com/well-known/wullup-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wullup-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/wullup-com/hosts/wullup-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wullup-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wullup-com/vendors/wullup-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wullup-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/wullup-com/security/wullup-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wullup-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wullup-com/security/wullup-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wullup-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wullup.com/
coverage:
  checked: '2026-11-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract is publicly available despite a documented API reference page.
  evidence:
  - status: 406
    url: https://api.wullup.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Wullup GmbH provides a free mobile and web platform that aggregates events such as concerts, club nights, festivals, and parties across cities in Germany. Users can see who from their crew is attending, receive a daily song recommendation, and access event details without purchasing tickets. The service is available on iOS, Android, and via the website, and sources event data from venue listings, organizers, and open tourism datasets.
layout: provider
modified: '2026-11-28'
name: Wullup GmbH
nav: Providers
network: true
overview: Wullup GmbH is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Event, Mobile App, Free, Germany, and Entertainment.
random_paper: 5
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 8.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.11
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
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 71.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wullup GmbH Domain Security
  slug: wullup-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wullup GmbH Vulnerability Disclosure
  slug: wullup-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: wullup-com
tags:
- Event
- Mobile App
- Free
- Germany
- Entertainment
- Company
website: https://wullup.com/
---
