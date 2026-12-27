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
- description: API reference for max4.live devices and search functionality
  name: Max4 Live API
  slug: max4-live-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/max4-live/llms/max4-live-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/max4-live-llms.txt
- group: other
  href: https://artifacts.apis.io/max4-live/hosts/max4-live-hosts.yml
  title: ''
  type: Hosts
  url: hosts/max4-live-hosts.yml
- group: other
  href: https://artifacts.apis.io/max4-live/vendors/max4-live-vendors.yml
  title: ''
  type: Vendors
  url: vendors/max4-live-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://max4.live/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://max4.live/privacy.html
- group: docs
  title: ''
  type: APIReference
  url: https://max4.live/device/10522/reference/
- group: auth
  href: https://artifacts.apis.io/max4-live/security/max4-live-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/max4-live-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://max4.live/
- group: company
  title: ''
  type: Blog
  url: https://max4.live/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://max4.live/guides/
- group: start
  title: ''
  type: GettingStarted
  url: https://max4.live/submit/
- group: operate
  title: ''
  type: Support
  url: https://max4.live/help.html
coverage:
  checked: '2026-11-18'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://max4.live/device/10522/reference/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: max4.live is an independent search engine and catalogue for Max for Live devices for Ableton Live. It aggregates over 9,000 devices from the maxforlive.com library and author‑submitted contributions, offering fuzzy search, filters by type, license and source, and provides detailed device pages. The service is operated by Squidcode LLC and aims to help musicians discover and share Max for Live extensions.
image: https://max4.live/og.png
layout: provider
modified: '2026-11-18'
name: max4.live
nav: Providers
network: true
overview: 'max4.live is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Search, Music, Ableton, Max for Live, and Catalog.


  max4.live''s developer surface includes API reference, engineering blog, documentation, getting-started guide, support, and 7 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 16.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.66
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.7
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/max4-live/max4-live-2026-12-08T230347.png
security:
- kind: domain-security
  name: max4.live Domain Security
  slug: max4-live-domain-security
  summary_line: TLSv1.3
slug: max4-live
tags:
- Search
- Music
- Ableton
- Max for Live
- Catalog
- Company
website: https://max4.live/
---
