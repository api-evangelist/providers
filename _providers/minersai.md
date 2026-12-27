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
  href: https://artifacts.apis.io/minersai/security/minersai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/minersai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.minersai.com
- group: company
  title: ''
  type: About
  url: https://www.minersai.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.minersai.com/resources/publications
- group: start
  title: ''
  type: Login
  url: https://app.minersai.com/auth/login
- group: start
  title: ''
  type: SignUp
  url: https://www.minersai.com/get-a-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.minersai.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.minersai.com/legal/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/minersai/
- group: commercial
  href: https://artifacts.apis.io/minersai/terms/minersai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/minersai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/minersai/privacy/minersai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/minersai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/minersai/eligibility/minersai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/minersai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/minersai/data-license/minersai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/minersai-data-license.yml
created: '2026-07-17'
description: MinersAI applies artificial intelligence and machine learning to geoscience data for mineral exploration, mining operations, public geological authorities, and mining & minerals investors. Founded and run by geologists (CEO Tomi de Lophem, CTO Mason Dykstra) and backed by Speedinvest and the Creative Destruction Lab, MinersAI structures, cleans, QCs, feature-engineers, and standardizes geochemical, geophysical, and remote-sensing datasets, then applies anomaly detection, heatmap generation, dimensionality reduction, and geostatistical interpolation to surface high-potential exploration targets. Its "geologists-in-the-loop" approach keeps domain experts central rather than replacing their expertise. The platform is delivered as a gated web application (app.minersai.com); there is no public developer API surface at this time.
image: https://cdn.prod.website-files.com/64c0c802311963241fd4286e/66f71898a272ae9e893bb37f_Favicon.png
layout: provider
modified: '2026-07-20'
name: Minersai
nav: Providers
network: true
overview: 'Minersai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Geoscience, and Mineral Exploration.


  Minersai''s developer surface includes engineering blog, signup flow, and 11 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 13.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.45
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/minersai/minersai-2026-08-07T172947.png
security:
- kind: domain-security
  name: Minersai Domain Security
  slug: minersai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: minersai
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Geoscience
- Mineral Exploration
- Mining
- Geology
- Data Standardization
website: https://www.minersai.com
---
