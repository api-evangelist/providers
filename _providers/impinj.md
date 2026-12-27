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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Impinj provides RFID platform APIs documented on their support site.
  name: Impinj API
  slug: impinj-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/impinj/well-known/impinj-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/impinj-well-known.yml
- group: other
  href: https://artifacts.apis.io/impinj/hosts/impinj-hosts.yml
  title: ''
  type: Hosts
  url: hosts/impinj-hosts.yml
- group: other
  href: https://artifacts.apis.io/impinj/vendors/impinj-vendors.yml
  title: ''
  type: Vendors
  url: vendors/impinj-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.impinj.com/
- group: auth
  href: https://artifacts.apis.io/impinj/security/impinj-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/impinj-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.impinj.com
- group: operate
  title: ''
  type: Support
  url: https://support.impinj.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.impinj.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.impinj.com/privacy-policy
coverage:
  checked: '2026-11-29'
  detail: Support site renders documentation via JavaScript, providing no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://support.impinj.com/software-services
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: Impinj, Inc. delivers physical intelligence that connects the physical world to AI‑powered digital systems. Its RFID‑based solutions enable real‑time operational insights for industries such as retail, logistics, healthcare, and manufacturing, helping businesses visualize everything, waste nothing, and act instantly. The company’s platform tracks billions of items, providing data for automated workflows and enhanced consumer experiences.
layout: provider
modified: '2026-11-29'
name: Impinj, Inc.
nav: Providers
network: true
overview: 'Impinj, Inc. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include RFID, Physical Intelligence, Supply Chain, Retail, and Manufacturing.


  Impinj, Inc.''s developer surface includes documentation, support, and 7 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 9.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.88
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 4.7
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/impinj/impinj-2026-12-08T220216.png
security:
- kind: domain-security
  name: Impinj, Inc. Domain Security
  slug: impinj-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: impinj
tags:
- RFID
- Physical Intelligence
- Supply Chain
- Retail
- Manufacturing
- Logistics
- IoT
website: https://www.impinj.com
---
