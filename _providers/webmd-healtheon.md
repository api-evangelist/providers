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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/webmd-healtheon/security/webmd-healtheon-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/webmd-healtheon-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/webmd-healtheon/well-known/webmd-healtheon-symptoms-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/webmd-healtheon-symptoms-security.txt
- group: auth
  href: https://artifacts.apis.io/webmd-healtheon/well-known/webmd-healtheon-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/webmd-healtheon-security.txt
- group: auth
  href: https://artifacts.apis.io/webmd-healtheon/well-known/webmd-healtheon-member-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/webmd-healtheon-member-security.txt
- group: auth
  href: https://artifacts.apis.io/webmd-healtheon/well-known/webmd-healtheon-doctor-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/webmd-healtheon-doctor-security.txt
- group: auth
  href: https://artifacts.apis.io/webmd-healtheon/well-known/webmd-healtheon-blogs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/webmd-healtheon-blogs-security.txt
- group: agent
  href: https://artifacts.apis.io/webmd-healtheon/well-known/webmd-healtheon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/webmd-healtheon-well-known.yml
- group: other
  href: https://artifacts.apis.io/webmd-healtheon/hosts/webmd-healtheon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/webmd-healtheon-hosts.yml
- group: other
  href: https://artifacts.apis.io/webmd-healtheon/vendors/webmd-healtheon-vendors.yml
  title: ''
  type: Vendors
  url: vendors/webmd-healtheon-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.webmd.com/news/default.htm
- group: auth
  href: https://artifacts.apis.io/webmd-healtheon/security/webmd-healtheon-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/webmd-healtheon-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/webmd-healtheon/security/webmd-healtheon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webmd-healtheon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.webmd.com/
coverage:
  checked: '2026-10-26'
  detail: WebMD does not provide a public developer program or API documentation.
  evidence:
  - status: 200
    url: https://www.webmd.com/robots.txt
  reason: no-developer-program
  state: none
created: '2026-10-26'
description: WebMD (Healtheon) provides health information, tools and services through its extensive online platform. It offers medical content, symptom checkers, drug information, and personalized health resources to consumers and professionals. The company integrates various APIs for content delivery, user personalization, and data analytics, supporting developers in building health‑focused applications and services.
image: https://img.lb.wbmdstatic.com/vim/live/webmd/consumer_assets/site_images/logos/webmd/web/webmd-logo-fb.jpg
layout: provider
modified: '2026-10-26'
name: WebMD (Healtheon)
nav: Providers
network: true
overview: WebMD (Healtheon) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Information, Consumer, and Professional.
random_paper: 4
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 12.1
      score: 10.7
      weight: 0.15
    base: 7.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.1
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/webmd-healtheon/webmd-healtheon-2026-11-03T150055.png
security:
- kind: domain-security
  name: WebMD (Healtheon) Domain Security
  slug: webmd-healtheon-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: WebMD (Healtheon) Vulnerability Disclosure
  slug: webmd-healtheon-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
slug: webmd-healtheon
tags:
- Company
- Health
- Information
- Consumer
- Professional
website: https://www.webmd.com/
---
