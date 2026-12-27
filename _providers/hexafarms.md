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
  href: https://artifacts.apis.io/hexafarms/security/hexafarms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hexafarms-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hexafarms.com
- group: company
  title: ''
  type: Blog
  url: https://www.hexafarms.com/resources/blog
- group: operate
  title: ''
  type: Support
  url: https://www.hexafarms.com/utility/get-in-contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.hexafarms.com/resources/faq
- group: start
  title: ''
  type: Login
  url: https://hexafarms.app/users/log_in
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hexafarms.com/utility/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hexafarms/
created: '2026-07-17'
description: Hexafarms GmbH is a Berlin-based agricultural technology company that builds AI-powered greenhouse optimization software for commercial growers. Its platform combines computer vision, environmental sensors, and machine learning to help greenhouse and foil-tunnel operations forecast yield, register crops, and detect pests and disease early. Products include AI yield forecasting (claimed up to 20% more accurate than traditional methods), automated crop registration via fruit and flower counting, pest and disease monitoring, and environmental sensing across crops such as strawberries, tomatoes, bell peppers, blueberries, cucumbers, raspberries, and aubergine. The product is delivered as a login-gated web application at hexafarms.app; no public developer API or documentation surface has been identified. Hexafarms was surfaced as a portfolio company of Speedinvest and added to the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hexafarms.png
layout: provider
modified: '2026-07-19'
name: Hexafarms
nav: Providers
network: true
overview: 'Hexafarms is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, AgTech, Greenhouse, and Artificial Intelligence.


  Hexafarms'' developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 8.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.39
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 6.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hexafarms/hexafarms-2026-07-25T221113.png
security:
- kind: domain-security
  name: Hexafarms Domain Security
  slug: hexafarms-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hexafarms
tags:
- Company
- Agriculture
- AgTech
- Greenhouse
- Artificial Intelligence
- Computer Vision
- Precision Agriculture
- Yield Forecasting
website: https://www.hexafarms.com
---
