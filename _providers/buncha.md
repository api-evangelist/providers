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
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.gobuncha.com
- group: company
  title: ''
  type: Blog
  url: https://www.gobuncha.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.gobuncha.com/download-buncha
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gobuncha.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gobuncha.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/buncha/security/buncha-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buncha-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/buncha/terms/buncha-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/buncha-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/buncha/privacy/buncha-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/buncha-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/buncha/eligibility/buncha-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/buncha-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/buncha/ai-preferences/buncha-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/buncha-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/buncha/data-license/buncha-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/buncha-data-license.yml
created: '2026-07-17'
description: Buncha is a scheduled neighborhood grocery delivery service operating across Minnesota and Michigan. Customers shop online from local partner retailers and receive their orders on set weekly routes, with a single refrigerated van consolidating multiple neighbors' orders into one trip for a $3.45 flat delivery fee. Professional personal shoppers hand-pick items into insulated bags, and the aggregated-route model is positioned to cut delivery CO2 emissions by up to 80% versus on-demand services. Buncha is offered through iOS and Android consumer apps and is backed by Foundry Group and Techstars. It is currently a consumer product with no public developer API surface.
image: https://static.wixstatic.com/media/964bd6_a70b9ba767c141eca92107bd56519dc9~mv2.png/v1/crop/x_64,y_0,w_2838,h_797/fill/w_210,h_59,al_c,q_85,usm_0.66_1.00_0.01,enc_avif,quality_auto/___fulllogo.png
layout: provider
modified: '2026-07-18'
name: Buncha
nav: Providers
network: true
overview: 'Buncha is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Grocery, Delivery, and Logistics.


  Buncha''s developer surface includes engineering blog, signup flow, and 9 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.53
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.5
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
screenshot: https://apis.io/screenshots/buncha/buncha-2026-07-25T204106.png
security:
- kind: domain-security
  name: Buncha Domain Security
  slug: buncha-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: buncha
tags:
- Company
- E-Commerce
- Grocery
- Delivery
- Logistics
- Consumer
- Sustainability
- Retail
website: https://www.gobuncha.com
---
