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
- group: auth
  href: https://artifacts.apis.io/scorpion/security/scorpion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scorpion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.scorpion.co
- group: company
  title: ''
  type: Blog
  url: https://www.scorpion.co/about-us/scorpion-news/
- group: start
  title: ''
  type: SignUp
  url: https://www.scorpion.co/get-started/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.scorpion.co/privacy-policy/
- group: other
  href: https://artifacts.apis.io/scorpion/privacy/scorpion-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scorpion-privacy-policy.yml
created: '2026-07-17'
description: Scorpion is an American marketing technology company that provides revenue-focused advertising, marketing, and software services to local and multi-location businesses in home services, legal, franchise, and healthcare verticals. Founded in 2001 by Rustin Kretz and headquartered in Salt Lake City, Utah (with major operations in Valencia, California), Scorpion pairs done-for-you digital advertising and SEO with its own AI-driven platform. In 2024 it launched RevenueMAX, an AI marketing platform built on Scorpion AI that aligns marketing spend, intake, and long-term revenue, and in 2025 it introduced Scorpion Convert, an AI intake-and-conversion product that automates response, scheduling, and voice/messaging engagement for missed leads. Scorpion is a services-and-platform provider; it does not publish a public developer API, developer portal, or SDKs.
image: https://www.scorpion.co/assets/social/social-share.jpg.webp
layout: provider
modified: '2026-07-21'
name: Scorpion
nav: Providers
network: true
overview: 'Scorpion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Advertising, Digital Marketing, and SEO.


  Scorpion''s developer surface includes engineering blog, signup flow, and 4 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 12.1
      score: 4.5
      weight: 0.15
    base: 9.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.82
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/scorpion/scorpion-2026-09-02T154553.png
security:
- kind: domain-security
  name: Scorpion Domain Security
  slug: scorpion-domain-security
  summary_line: TLSv1.3 · DMARC
slug: scorpion
tags:
- Company
- Marketing
- Advertising
- Digital Marketing
- SEO
- Lead Generation
- Local Business
- Home Services
- Legal
- Franchise
- Healthcare
- Artificial Intelligence
- Software-as-a-Service
website: https://www.scorpion.co
---
