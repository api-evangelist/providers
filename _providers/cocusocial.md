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
  href: https://artifacts.apis.io/cocusocial/hosts/cocusocial-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cocusocial-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cocusocial.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cocusocial.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://cocusocial.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cocusocial
- group: auth
  href: https://artifacts.apis.io/cocusocial/security/cocusocial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cocusocial-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.cocusocial.com
coverage:
  checked: '2026-12-14'
  detail: The main website returns only a JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: http://www.cocusocial.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: CocuSocial is a culinary events platform that offers hands‑on cooking, baking, wine‑tasting and mixology classes led by professional chefs at unique venues across major US cities and online. Participants can book private events, purchase gift cards, and join a community of food enthusiasts. The service emphasizes social learning, high‑quality instruction, and memorable dining experiences, positioning itself as a premium social cooking marketplace.
image: https://dwqrfnl5pkyls.cloudfront.net/cocusocial-facebook-og-1200x630.png
layout: provider
modified: '2026-12-14'
name: CocuSocial
nav: Providers
network: true
overview: 'CocuSocial is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cooking Classes, Private Events, Food and Beverage, Online Classes, and Restaurant Venues.


  CocuSocial''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 9.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.36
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 8.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CocuSocial Domain Security
  slug: cocusocial-domain-security
  summary_line: TLSv1.2 · DMARC
slug: cocusocial
tags:
- Cooking Classes
- Private Events
- Food and Beverage
- Online Classes
- Restaurant Venues
website: http://www.cocusocial.com
---
