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
- description: Provides property data APIs as described on the developer portal.
  name: wheretolive API
  slug: wheretolive-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/wheretolive-xyz/llms/wheretolive-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wheretolive-xyz-llms.txt
- group: other
  href: https://artifacts.apis.io/wheretolive-xyz/hosts/wheretolive-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wheretolive-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/wheretolive-xyz/vendors/wheretolive-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wheretolive-xyz-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wheretolive.xyz/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wheretolive.xyz/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://wheretolive.xyz/press
- group: docs
  title: ''
  type: Documentation
  url: https://wheretolive.xyz/guides/check-a-london-property
- group: start
  title: ''
  type: DeveloperPortal
  url: https://wheretolive.xyz/developers
- group: auth
  href: https://artifacts.apis.io/wheretolive-xyz/security/wheretolive-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wheretolive-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wheretolive.xyz/
coverage:
  checked: '2026-11-28'
  detail: Developer portal pages are heavily JavaScript rendered, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://wheretolive.xyz/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: wheretolive.xyz provides comprehensive London property data, including sold prices, rents, crime statistics, school information, flood risk, and commute times by postcode district. Users can query listings, check planning permissions, and set up custom radars to monitor changes. The service aggregates public records to offer transparent, up-to-date real estate insights for residents, buyers, and researchers.
image: https://wheretolive.xyz/wtl-mark.svg
layout: provider
modified: '2026-11-28'
name: wheretolive.xyz
nav: Providers
network: true
overview: 'wheretolive.xyz is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, London, Property Data, and Housing.


  wheretolive.xyz''s developer surface includes documentation and 9 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.84
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: wheretolive.xyz Domain Security
  slug: wheretolive-xyz-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wheretolive-xyz
tags:
- Real Estate
- London
- Property Data
- Housing
website: https://wheretolive.xyz/
---
