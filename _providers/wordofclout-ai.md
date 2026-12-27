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
  href: https://artifacts.apis.io/wordofclout-ai/hosts/wordofclout-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wordofclout-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/wordofclout-ai/vendors/wordofclout-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wordofclout-ai-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://wordofclout.ai/media
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wordofclout
- group: auth
  href: https://artifacts.apis.io/wordofclout-ai/security/wordofclout-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wordofclout-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wordofclout.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wordofclout.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wordofclout.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://wordofclout.ai/support
coverage:
  checked: '2026-11-29'
  detail: The provider's website offers no public API documentation or machine‑readable specifications despite having a developer portal link.
  evidence:
  - status: 404
    url: https://api.wordofclout.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Word Of Clout is a Florida‑based platform that connects media, event organizers, creators, and brands through sponsor‑driven challenges and rewards. Participants post about events or brands, earning clout points that can be redeemed for benefits. The service emphasizes privacy, minimal tracking, and transparent data handling, with all interactions hosted on Vercel. It aims to amplify word‑of‑mouth marketing by turning organic social posts into measurable sponsorship outcomes.
image: https://wordofclout.ai/assets/share/woc-agency-v1.png
layout: provider
modified: '2026-11-28'
name: Word Of Clout
nav: Providers
network: true
overview: 'Word Of Clout is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Media, Event, Creators, Brands, and Sponsorship.


  Word Of Clout''s developer surface includes support and 8 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.14
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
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
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Word Of Clout Domain Security
  slug: wordofclout-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wordofclout-ai
tags:
- Media
- Event
- Creators
- Brands
- Sponsorship
website: https://wordofclout.ai/
---
