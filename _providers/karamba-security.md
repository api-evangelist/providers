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
  href: https://artifacts.apis.io/karamba-security/hosts/karamba-security-hosts.yml
  title: ''
  type: Hosts
  url: hosts/karamba-security-hosts.yml
- group: other
  href: https://artifacts.apis.io/karamba-security/vendors/karamba-security-vendors.yml
  title: ''
  type: Vendors
  url: vendors/karamba-security-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://karambasecurity.com/about/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://karambasecurity.com/media
- group: company
  title: ''
  type: Blog
  url: https://karambasecurity.com/blog
- group: auth
  href: https://artifacts.apis.io/karamba-security/security/karamba-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/karamba-security-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://karambasecurity.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://karambasecurity.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-04'
description: Karamba Security provides end‑to‑end product security solutions for edge devices, on‑device containers and firmware. Their XGuard runtime protection and VCode supply‑chain intelligence enforce eight independent security controls, block AI‑enabled attacks, generate SBOMs and ensure compliance with regulations such as NIS2 and the EU Cyber Resilience Act. Trusted by global enterprises, they secure millions of deployed devices across industries.
image: https://karambasecurity.com/static/images/logos/karamba-link-preview.png
layout: provider
modified: '2026-12-04'
name: Karamba Security
nav: Providers
network: true
overview: 'Karamba Security is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, IoT, Edge, and Firmware.


  Karamba Security''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 7.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.62
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/karamba-security/karamba-security-2026-12-08T222433.png
security:
- kind: domain-security
  name: Karamba Security Domain Security
  slug: karamba-security-domain-security
  summary_line: TLSv1.3 · DMARC
slug: karamba-security
tags:
- Company
- Security
- IoT
- Edge
- Firmware
- Cybersecurity
website: https://karambasecurity.com/
---
