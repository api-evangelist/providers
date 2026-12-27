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
api_count: 1
apis:
- description: Custom musical gifts API allowing creation of personalized music box tunes.
  name: MusicBoxMelodies API
  slug: musicboxmelodies-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/musicboxmelodies-com/llms/musicboxmelodies-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/musicboxmelodies-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/musicboxmelodies-com/well-known/musicboxmelodies-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/musicboxmelodies-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/musicboxmelodies-com/hosts/musicboxmelodies-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/musicboxmelodies-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/musicboxmelodies-com/vendors/musicboxmelodies-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/musicboxmelodies-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://musicboxmelodies.com/register
- group: auth
  href: https://artifacts.apis.io/musicboxmelodies-com/security/musicboxmelodies-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/musicboxmelodies-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://musicboxmelodies.com/
- group: company
  title: ''
  type: Blog
  url: https://musicboxmelodies.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://musicboxmelodies.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://musicboxmelodies.com/terms
created: '2026-11-18'
description: MusicBoxMelodies offers custom musical gifts by allowing users to create personalized music box tunes and digital music boxes. Customers can upload any song, customize the melody, and order a hand‑crank music box or digital strip design. The service includes an AI‑assisted composer, a marketplace of user‑created tunes, and a blog with music‑box related content. MusicBoxMelodies aims to turn favorite songs into timeless, handcrafted keepsakes for gifts and personal enjoyment.
layout: provider
modified: '2026-11-18'
name: MusicBoxMelodies
nav: Providers
network: true
overview: 'MusicBoxMelodies is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Music and Digital Music Box.


  MusicBoxMelodies'' developer surface includes signup flow, engineering blog, and 8 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 11.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.2
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MusicBoxMelodies Domain Security
  slug: musicboxmelodies-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: musicboxmelodies-com
tags:
- Music
- Digital Music Box
website: https://musicboxmelodies.com/
---
