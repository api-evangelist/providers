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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference discovered at https://handsfreelabs.com/api
  name: HandsFree Labs API
  slug: handsfree-labs-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/handsfree-labs-inc/llms/handsfree-labs-inc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/handsfree-labs-inc-llms.txt
- group: agent
  href: https://artifacts.apis.io/handsfree-labs-inc/well-known/handsfree-labs-inc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/handsfree-labs-inc-well-known.yml
- group: other
  href: https://artifacts.apis.io/handsfree-labs-inc/hosts/handsfree-labs-inc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/handsfree-labs-inc-hosts.yml
- group: other
  href: https://artifacts.apis.io/handsfree-labs-inc/vendors/handsfree-labs-inc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/handsfree-labs-inc-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://handsfreelabs.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://handsfreelabs.com/blogs/news
- group: auth
  href: https://artifacts.apis.io/handsfree-labs-inc/security/handsfree-labs-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/handsfree-labs-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://handsfreelabs.com/
coverage:
  checked: '2026-12-03'
  detail: The provider's website returns a JavaScript shell with no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://handsfreelabs.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-03'
description: 'HandsFree Labs, Inc. is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-03'
name: HandsFree Labs, Inc.
nav: Providers
network: true
overview: HandsFree Labs, Inc. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Footwear, Licensing, Patents, Technology, and Performance.
random_paper: 6
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 7.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.85
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/handsfree-labs-inc/handsfree-labs-inc-2026-12-08T213841.png
security:
- kind: domain-security
  name: HandsFree Labs, Inc. Domain Security
  slug: handsfree-labs-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: handsfree-labs-inc
tags:
- Footwear
- Licensing
- Patents
- Technology
- Performance
- Outdoor
website: https://handsfreelabs.com/
---
