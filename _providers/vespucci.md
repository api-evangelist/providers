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
  href: https://artifacts.apis.io/vespucci/security/vespucci-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vespucci-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vespuccianalytics.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vespuccianalytics.com
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.vespuccianalytics.com/account/register
- group: start
  title: ''
  type: Login
  url: https://dashboard.vespuccianalytics.com/account/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.notion.so/vespucci/Privacy-Policy-35ad2f80f74644b0a6fb20595744ccb1
- group: agent
  href: https://artifacts.apis.io/vespucci/llms/vespucci-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vespucci-llms.txt
created: '2026-07-17'
description: Vespucci (Vespucci Analytics) is a product-analytics platform that helps teams understand why their users engage with a product. Rather than replacing existing analytics, it connects to the event data companies already collect in Amplitude or Segment (via Reverse ETL) and applies statistical and AI models to automatically surface the drivers of activation, retention, churn, and engagement. It provides 24/7 monitoring with automated alerts when behavioral patterns shift, user segmentation, and story-style dashboards, and can push identified segments to activation tools such as OneSignal, MailChimp, and Brevo. Founded in 2021 and based in Brussels, Belgium, Vespucci is backed by Seedcamp.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vespucci.png
layout: provider
modified: '2026-07-21'
name: Vespucci
nav: Providers
network: true
overview: 'Vespucci is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analytics, Product Analytics, Data, and Machine Learning.


  Vespucci''s developer surface includes documentation, signup flow, and 5 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 9.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.65
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 13.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - belgium
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 7.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vespucci/vespucci-2026-09-02T165817.png
security:
- kind: domain-security
  name: Vespucci Domain Security
  slug: vespucci-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vespucci
tags:
- Company
- Analytics
- Product Analytics
- Data
- Machine Learning
- User Behavior
- Segmentation
- Software-as-a-Service
website: https://vespuccianalytics.com
---
