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
  url: https://sketchdeck.ai/
- group: company
  title: ''
  type: Blog
  url: https://sketchdeck.ai/blog/
- group: operate
  title: ''
  type: Support
  url: https://sketchdeck.ai/contact/
- group: start
  title: ''
  type: SignUp
  url: https://sketchdeck.ai/demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sketchdeck.ai/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sketchdeck.ai/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/sketchdeckai/security/sketchdeckai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sketchdeckai-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/sketchdeckai/terms/sketchdeckai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sketchdeckai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sketchdeckai/privacy/sketchdeckai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sketchdeckai-privacy-policy.yml
created: '2026-07-17'
description: SketchDeck.ai is a B2B SaaS company whose flagship product, LIFT, is AI-powered material takeoff and counting software for the structural steel fabrication and erection industry. LIFT analyzes uploaded blueprints and shop drawings to automatically extract quantities and generate Bills of Materials, with claimed 95-99% accuracy and up to an 80% reduction in takeoff time so estimators can complete bids in minutes rather than hours or days. The platform adds revision management and exports data to industry estimating programs; the company reports more than $25 billion in projects bid through LIFT to date. SketchDeck.ai is a Techstars-backed startup. As of this enrichment pass the company publishes a marketing and demo-request website only - there is no public API, developer portal, SDK, or machine-readable specification surface to catalog.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sketchdeckai.png
layout: provider
modified: '2026-07-21'
name: Sketchdeck.ai
nav: Providers
network: true
overview: 'Sketchdeck.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Structural Steel, Steel Estimating, and Takeoff Software.


  Sketchdeck.ai''s developer surface includes engineering blog, support, signup flow, and 6 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 14.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.42
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sketchdeckai/sketchdeckai-2026-09-02T155717.png
security:
- kind: domain-security
  name: Sketchdeck.ai Domain Security
  slug: sketchdeckai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sketchdeckai
tags:
- Company
- Construction
- Structural Steel
- Steel Estimating
- Takeoff Software
- Bill of Materials
- Artificial Intelligence
- Software-as-a-Service
website: https://sketchdeck.ai/
---
