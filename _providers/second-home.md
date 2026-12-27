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
  href: https://artifacts.apis.io/second-home/security/second-home-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/second-home-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://secondhome.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://secondhome.io/day-passes/
- group: operate
  title: ''
  type: Support
  url: https://secondhome.io/contact/
- group: operate
  title: ''
  type: HelpCenter
  url: https://secondhome.io/faqs/
- group: start
  title: ''
  type: Login
  url: https://spitalfields.secondhome.io/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://secondhome.io/privacy-policy/
- group: other
  href: https://artifacts.apis.io/second-home/privacy/second-home-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/second-home-privacy-policy.yml
created: '2026-07-17'
description: Second Home is a flexible workspace and cultural venue provider committed to supporting entrepreneurship, innovation, and community, with locations in London (Spitalfields and Holland Park) and Lisbon (Mercado da Ribeira). It offers coworking (resident and roaming desks), private offices, day passes, meeting-room and venue hire, and a program of cultural events. Surfaced as a portfolio company of Index Ventures and added to the API Evangelist network; enrichment found no public API, developer portal, or machine-readable developer surface — this is a consumer/business workspace brand rather than an API producer.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/second-home.png
layout: provider
modified: '2026-07-21'
name: Second Home
nav: Providers
network: true
overview: 'Second Home is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Future Of Work, Co-Working, Workspace, and Flexible Office.


  Second Home''s developer surface includes pricing, support, and 6 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.76
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/second-home/second-home-2026-09-02T154658.png
security:
- kind: domain-security
  name: Second Home Domain Security
  slug: second-home-domain-security
  summary_line: TLSv1.3 · DMARC
slug: second-home
tags:
- Company
- Future Of Work
- Co-Working
- Workspace
- Flexible Office
- Cultural Venue
- Real Estate
- Community
website: https://secondhome.io/
---
