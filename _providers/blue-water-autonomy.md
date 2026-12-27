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
  type: Website
  url: https://www.blw.ai
- group: company
  title: ''
  type: Blog
  url: https://www.blw.ai/logbook
- group: operate
  title: ''
  type: Support
  url: https://www.blw.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blw.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blw.ai/privacy-policy
- group: company
  title: ''
  type: Press
  url: https://www.blw.ai/press
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/blue-water-autonomy/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/BlueWaterShips
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@bluewaterautonomyofficial
- group: auth
  href: https://artifacts.apis.io/blue-water-autonomy/security/blue-water-autonomy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blue-water-autonomy-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/blue-water-autonomy/terms/blue-water-autonomy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blue-water-autonomy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blue-water-autonomy/privacy/blue-water-autonomy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blue-water-autonomy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blue-water-autonomy/eligibility/blue-water-autonomy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blue-water-autonomy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/blue-water-autonomy/ai-preferences/blue-water-autonomy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/blue-water-autonomy-ai-preferences.yml
created: '2026-07-17'
description: Blue Water Autonomy is a Boston-based defense technology company building autonomous warships for open-ocean operations, with the goal of revitalizing U.S. shipbuilding through scalable, reliable, uncrewed naval vessels. Founded in 2025 by Rylan Hamilton (ex-U.S. Navy officer and founder of 6 River Systems), Scott N. Miller (ocean engineer and early iRobot engineer), and Austin Gray (former Navy intelligence officer), the company unveiled its 190-foot Liberty Class autonomous ship platform for the U.S. Navy in February 2026. Backed by a $50M Series A led by GV, Blue Water Autonomy operates from offices in Boston MA, Washington DC, Morgan City LA, and San Diego CA. This is a company profile in the API Evangelist network; the company publishes no public API, developer portal, or SDK surface as of this enrichment pass.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blue-water-autonomy.png
layout: provider
modified: '2026-07-18'
name: Blue Water Autonomy
nav: Providers
network: true
overview: 'Blue Water Autonomy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Frontier Tech, Defense, Autonomous Systems, and Maritime.


  Blue Water Autonomy''s developer surface includes engineering blog, support, YouTube channel, and 11 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.7
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blue-water-autonomy/blue-water-autonomy-2026-07-25T203437.png
security:
- kind: domain-security
  name: Blue Water Autonomy Domain Security
  slug: blue-water-autonomy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: blue-water-autonomy
tags:
- Company
- Frontier Tech
- Defense
- Autonomous Systems
- Maritime
- Robotics
- Shipbuilding
- National Security
website: https://www.blw.ai
---
