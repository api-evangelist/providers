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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/surround-sound-media/hosts/surround-sound-media-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/surround-sound-media-hosts.yml
- group: other
  href: https://artifacts.apis.io/surround-sound-media/vendors/surround-sound-media-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/surround-sound-media-vendors.yml
- group: auth
  href: https://artifacts.apis.io/surround-sound-media/security/surround-sound-media-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/surround-sound-media-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://surroundsoundnews.com
- group: company
  title: ''
  type: About
  url: https://surroundsoundnews.com/about
- group: operate
  title: ''
  type: Support
  url: https://surroundsoundnews.com/contact
- group: company
  title: ''
  type: Newsroom
  url: https://surroundsoundnews.com/newsroom
- group: company
  title: ''
  type: Careers
  url: https://surroundsoundnews.com/careers
- group: other
  title: ''
  type: Labs
  url: https://surroundsoundnews.com/labs
created: '2026-12-23'
description: Surround Sound Media is a US community-news company that operates a network of local newsrooms (Surround Sound News outlets in metro areas and regions across the country), combining experienced journalists and editorial standards with artificial intelligence to monitor public information and make local journalism sustainable. Its Surround Sound Labs builds free public tools such as The Civic Map, an interactive atlas of U.S. civic boundaries, demographics and representatives built on open government data. Founded by CEO Bobby Kellman; backed by Bullpen Capital.
image: https://surroundsoundnews.com/og-image.png?v=20261028
layout: provider
modified: '2026-12-23'
name: Surround Sound Media
nav: Providers
network: true
overview: 'Surround Sound Media is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Local News, Journalism, and Artificial Intelligence.


  Surround Sound Media''s developer surface includes support and 8 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 13.3
      score: 1.0
      weight: 0.15
    base: 5.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.1
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Surround Sound Media Domain Security
  slug: surround-sound-media-domain-security
  summary_line: TLSv1.3 · DMARC
slug: surround-sound-media
tags:
- Company
- Media
- Local News
- Journalism
- Artificial Intelligence
- Civic Data
- Publishing
website: https://surroundsoundnews.com
---
