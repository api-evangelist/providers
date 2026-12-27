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
- group: auth
  href: https://artifacts.apis.io/fwb/security/fwb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fwb-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fwb.help/
- group: start
  title: ''
  type: SignUp
  url: https://fwb.help/membership
- group: company
  title: ''
  type: Blog
  url: https://fwb.help/editorial
- group: other
  title: ''
  type: Governance
  url: https://fwb.help/governance
- group: other
  title: ''
  type: Events
  url: https://fwb.help/events
- group: company
  title: ''
  type: About
  url: https://fwb.help/about
created: '2026-07-17'
description: Friends With Benefits (FWB) is a Web3 cultural community and member-owned organization that blends online culture, IRL events, and token-gated membership. It operates the $FWB token, publishes an editorial arm, runs member governance, and produces gatherings such as FWB FEST (its annual festival in Idyllwild, CA) alongside builder programs like World Build Labs. Surfaced as a portfolio company of Kindred Ventures and added to the API Evangelist network. At the time of enrichment FWB publishes no public API, developer portal, SDK, or machine-readable developer surface — this profile captures its public identity and member-facing web properties.
image: https://cdn.sanity.io/images/r5wb1grj/production/90e19c8fe89113f24b89172b44abe0b49f6dba44-1200x701.png
layout: provider
modified: '2026-07-19'
name: Fwb
nav: Providers
network: true
overview: 'Fwb is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Community, DAO, and Membership.


  Fwb''s developer surface includes signup flow, engineering blog, and 5 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 7.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.47
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fwb/fwb-2026-07-25T215337.png
security:
- kind: domain-security
  name: Fwb Domain Security
  slug: fwb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fwb
tags:
- Company
- Web3
- Community
- DAO
- Membership
- Event
- Culture
- Governance
website: https://fwb.help/
---
