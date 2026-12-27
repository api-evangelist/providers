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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/kinetictechnologies/well-known/kinetictechnologies-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kinetictechnologies-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kinet-ic.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kinet-ic.com/privacy-policy/
- group: other
  href: https://artifacts.apis.io/kinetictechnologies/hosts/kinetictechnologies-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kinetictechnologies-hosts.yml
- group: auth
  href: https://artifacts.apis.io/kinetictechnologies/security/kinetictechnologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kinetictechnologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kinet-ic.com
coverage:
  detail: the company's own front door answers a browser with an anti-bot challenge, so nothing behind it is reachable by any reader
  evidence:
  - status: 403
    url: https://equityzen.com/company/kinetictechnologies
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-05'
description: Kinetic Technologies designs proprietary analog and mixed‑signal power integrated circuits that provide protection, conversion and specialized functions such as LED backlight, RGB driver and Power over Ethernet. The company supplies these silicon solutions to hardware manufacturers in enterprise and cloud infrastructure, automotive and industrial automation, and personal electronics and mobile devices.
layout: provider
modified: '2026-12-05'
name: Kinetictechnologies
nav: Providers
network: true
overview: Kinetictechnologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Protection, Conversion, LED Drivers, Power over Ethernet, and Automotive.
random_paper: 27
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 13.2
      score: 13.8
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.95
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kinetictechnologies/kinetictechnologies-2026-12-08T222817.png
security:
- kind: domain-security
  name: Kinetictechnologies Domain Security
  slug: kinetictechnologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kinetictechnologies
tags:
- Protection
- Conversion
- LED Drivers
- Power over Ethernet
- Automotive
- Enterprise
- Mobile
- Semiconductors
website: https://www.kinet-ic.com
---
