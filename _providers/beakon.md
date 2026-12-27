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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/beakon/hosts/beakon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beakon-hosts.yml
- group: other
  href: https://artifacts.apis.io/beakon/vendors/beakon-vendors.yml
  title: ''
  type: Vendors
  url: vendors/beakon-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.beakon.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://beakon.com/privacy
- group: start
  title: ''
  type: Login
  url: https://console.beakon.com/login
- group: auth
  href: https://artifacts.apis.io/beakon/security/beakon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beakon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.beakon.com/
coverage:
  checked: '2026-12-10'
  detail: API host https://api.beakon.com returned 403 for all attempted OpenAPI spec URLs, and no documentation host was identified.
  evidence:
  - status: 403
    url: https://api.beakon.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-10'
description: Beakon provides physical threat intelligence using AI to listen to live first‑responder radio, monitor news and social media, and turn raw signals into verified, real‑time threat intelligence. Their platform offers threat detection and response, mass notification, and online threat monitoring for facilities, executives and brands, helping organizations act quickly to emerging physical security incidents.
image: https://beakon.com/og-image.jpg
layout: provider
modified: '2026-12-10'
name: Beakon
nav: Providers
network: true
overview: 'Beakon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Physical Security, Artificial Intelligence, Threat Intelligence, and Real-Time.


  Beakon''s developer surface includes support and 6 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 9.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.31
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Beakon Domain Security
  slug: beakon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: beakon
tags:
- Company
- Physical Security
- Artificial Intelligence
- Threat Intelligence
- Real-Time
website: https://www.beakon.com/
---
