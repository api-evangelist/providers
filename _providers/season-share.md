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
- group: company
  title: ''
  type: Blog
  url: https://www.seasonshare.com/blog
- group: company
  title: ''
  type: Website
  url: https://seasonshare.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cdn.prod.website-files.com/5ed7df6fe67e862e0a62f9f2/616882d2b691e09f75348396_Terms%20%26%20Conditions.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cdn.prod.website-files.com/5ed7df6fe67e862e0a62f9f2/63c05d80816dac05b5b34ac7_seasonshare%20CCPA%20Privacy%20Policy%20Agreement.pdf
- group: auth
  href: https://artifacts.apis.io/season-share/security/season-share-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/season-share-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/season-share/terms/season-share-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/season-share-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/season-share/privacy/season-share-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/season-share-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/season-share/eligibility/season-share-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/season-share-eligibility.yml
created: '2026-07-17'
description: Season Share (SeasonShare) is a ticketing technology platform for sports and entertainment venues. Its subscription-pass, last-minute, student, and credit-based products — Pass, Flow, Flex, and LivePass — help teams and venues reach younger fans, capture first-party data, and build recurring ticket revenue. It reports $100M+ in ticket inventory delivered and 1.5M tickets purchased, and is used by 30+ franchises including the Sacramento Kings, New Jersey Devils, Arizona Diamondbacks, and Nashville Predators. This profile was surfaced as a Techstars portfolio company; no public API, developer portal, or OpenAPI surface was found during enrichment.
image: https://cdn.prod.website-files.com/63caf77557e1cb278689bce3/63cb0319664ebfaf19d38fa5_Frame%20115.jpg
layout: provider
modified: '2026-10-06'
name: Season Share
nav: Providers
network: true
overview: 'Season Share is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ticketing, Sports, Entertainment, and Event.


  Season Share''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 10.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.83
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.8
  provenance: null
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
screenshot: https://apis.io/screenshots/season-share/season-share-2026-09-02T154643.png
security:
- kind: domain-security
  name: Season Share Domain Security
  slug: season-share-domain-security
  summary_line: TLSv1.3 · DMARC
slug: season-share
tags:
- Company
- Ticketing
- Sports
- Entertainment
- Event
- Fan Engagement
- Software-as-a-Service
website: https://seasonshare.com/
---
