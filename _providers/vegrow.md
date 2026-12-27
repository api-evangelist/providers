---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/vegrow/security/vegrow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vegrow-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/vegrow/llms/vegrow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vegrow-llms.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vegrow.in/privacy-policy/
- group: company
  title: ''
  type: Website
  url: https://www.vegrow.in
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Vegrow
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vegrow/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/profile.php?id=100054631036463
created: '2026-07-17'
description: Vegrow is a Bengaluru-based B2B fruits marketplace founded in 2020 by IIT alumni that connects Indian fruit farmers with demand outlets across retail channels, using technology to match produce such as apples, bananas, pomegranates, and grapes with buyers, handling grading, sorting, quality assurance, and delivery, and paying farmers digitally. Backed by GIC, Prosus Ventures, Matrix Partners India, Elevation Capital, Lightspeed, and Ankur Capital, it raised a $46M round led by GIC in December 2023. Vegrow publishes no public API or developer program today.
image: https://www.vegrow.in/assets/logo/logo_full.webp
layout: provider
modified: '2026-07-21'
name: Vegrow
nav: Providers
network: true
overview: Vegrow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AgTech, Agriculture, Marketplace, and B2B.
random_paper: 26
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 7.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.7
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 5.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vegrow/vegrow-2026-09-02T165602.png
security:
- kind: domain-security
  name: Vegrow Domain Security
  slug: vegrow-domain-security
  summary_line: TLSv1.3
slug: vegrow
tags:
- Company
- AgTech
- Agriculture
- Marketplace
- B2B
- Fruits
- India
website: https://www.vegrow.in
---
