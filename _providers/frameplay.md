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
  href: https://artifacts.apis.io/frameplay/hosts/frameplay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/frameplay-hosts.yml
- group: other
  href: https://artifacts.apis.io/frameplay/vendors/frameplay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/frameplay-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://frameplay.com/team/
- group: auth
  href: https://artifacts.apis.io/frameplay/security/frameplay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frameplay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://frameplay.com
- group: docs
  title: ''
  type: Documentation
  url: https://frameplay.com/resources/
- group: docs
  title: ''
  type: APIReference
  url: https://frameplay.com/resources/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://frameplay.com/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://frameplay.com/advertisers/
- group: company
  title: ''
  type: Blog
  url: https://frameplay.com/resources/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://frameplay.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://frameplay.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://frameplay.com/contact/
coverage:
  checked: '2026-12-02'
  detail: The frameplay.io website hosts unrelated manga content and provides no developer documentation or API specifications.
  evidence:
  - status: 200
    url: https://frameplay.io
  reason: not-a-software-company
  state: none
created: '2026-12-02'
description: Frameplay provides intrinsic in‑game advertising solutions that enable brands to reach gamers within the gaming environment. By integrating ad placements directly into game experiences, Frameplay helps advertisers capture attention without disrupting gameplay. The platform offers tools for both advertisers and developers, including monetization options, analytics, and brand‑safe environments. Frameplay’s mission is to transform in‑game media into a measurable, effective channel for digital advertising, supporting campaigns across multiple game titles and platforms.
layout: provider
modified: '2026-12-02'
name: Frameplay
nav: Providers
network: true
overview: 'Frameplay is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, Gaming, In-Game, Marketing, and Technology.


  Frameplay''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, and 8 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.06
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
    developer_ergonomics: 44.2
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/frameplay/frameplay-2026-12-08T210701.png
security:
- kind: domain-security
  name: Frameplay Domain Security
  slug: frameplay-domain-security
  summary_line: TLSv1.3 · DMARC
slug: frameplay
tags:
- Advertising
- Gaming
- In-Game
- Marketing
- Technology
website: https://frameplay.com
---
