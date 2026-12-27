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
    agentic_commerce: platform
    auth_clarity: served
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
  score: 7.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/evenrealities/well-known/evenrealities-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/evenrealities-well-known.yml
- group: other
  href: https://artifacts.apis.io/evenrealities/hosts/evenrealities-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evenrealities-hosts.yml
- group: other
  href: https://artifacts.apis.io/evenrealities/vendors/evenrealities-vendors.yml
  title: ''
  type: Vendors
  url: vendors/evenrealities-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.evenrealities.com/policies/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.evenrealities.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.evenrealities.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.evenrealities.com/press
- group: company
  title: ''
  type: Blog
  url: https://www.evenrealities.com/blog
- group: auth
  href: https://artifacts.apis.io/evenrealities/security/evenrealities-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evenrealities-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.evenrealities.com
coverage:
  checked: '2026-12-01'
  detail: No public developer program or API documentation was found; the only discovered endpoint returned 404.
  evidence:
  - status: 404
    url: https://www.evenrealities.com/api/mcp
  reason: no-developer-program
  state: none
created: '2026-12-01'
description: Even Realities develops wearable technology focused on smart glasses that integrate digital information into everyday eyewear. Their products combine optical engineering, augmented reality displays, and AI to provide real-time translation, navigation, note display, and productivity tools via a companion mobile app. The company also offers a developer platform for building applications on its smart glasses ecosystem. Founded in 2023, Even Realities operates in manufacturing, hardware, and software industries, targeting both consumers and enterprise users.
image: https://cdn.sanity.io/images/wfyhg2qw/production/fa29f360026bf5c4e080b217180e646d580402f3-1200x630.jpg
layout: provider
modified: '2026-12-01'
name: Even Realities
nav: Providers
network: true
overview: 'Even Realities is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Wearables, Augmented Reality, Smart Glasses, Hardware, and Software.


  Even Realities'' developer surface includes support, engineering blog, and 8 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 9.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.98
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Even Realities Domain Security
  slug: evenrealities-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: evenrealities
tags:
- Wearables
- Augmented Reality
- Smart Glasses
- Hardware
- Software
website: https://www.evenrealities.com
---
