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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://partiful.com
- group: operate
  title: ''
  type: Support
  url: https://help.partiful.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://partiful.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://partiful.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://partiful.com/terms
- group: auth
  href: https://artifacts.apis.io/partiful/security/partiful-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/partiful-domain-security.yml
- group: other
  href: https://artifacts.apis.io/partiful/privacy/partiful-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/partiful-privacy-policy.yml
created: '2026-07-17'
description: Partiful is a free consumer event-invitation and party-planning platform for creating customized digital invites, managing RSVPs, coordinating guests with polls and custom questions, sending text-blast updates, selling tickets or collecting payments via a Stripe integration, and sharing event photos across web, iOS, and Android. It was surfaced as a portfolio company of Bond Capital, Canaan Partners, GV, and Initialized Capital. Partiful publishes no official public developer API or developer portal; a community-maintained reverse-engineered client library exists on GitHub but is not first-party. This profile captures the provider identity and probed domain-security posture.
image: https://framerusercontent.com/images/nmEtO7Or6QjCxmQSTLDrLUZ9A.png
layout: provider
modified: '2026-07-20'
name: Partiful
nav: Providers
network: true
overview: 'Partiful is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Event, Invitations, and Party Planning.


  Partiful''s developer surface includes support, engineering blog, and 5 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.72
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/partiful/partiful-2026-08-07T191510.png
security:
- kind: domain-security
  name: Partiful Domain Security
  slug: partiful-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: partiful
tags:
- Company
- Consumer
- Event
- Invitations
- Party Planning
- RSVP
- Social
website: https://partiful.com
---
