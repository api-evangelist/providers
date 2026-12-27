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
  href: https://artifacts.apis.io/aspect-health/security/aspect-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aspect-health-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/aspect-health/llms/aspect-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aspect-health-llms.txt
- group: company
  title: ''
  type: Website
  url: https://aspect-health.com/
- group: company
  title: ''
  type: Blog
  url: https://www.aspect-health.com/blog
- group: operate
  title: ''
  type: Support
  url: https://aspect-health.com/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://pcosplan.aspect-health.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aspectapp.notion.site/Terms-and-Conditions-of-Aspect-Health-Global-Inc-043b226275a14902b3b85b12a2fd4ebe
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cdn.prod.website-files.com/5e185e46d27bcfd7730106db/68ef8feaec90e26d40abfae5_Privacy%20Policy%2010_15_2025.pdf
- group: other
  href: https://artifacts.apis.io/aspect-health/privacy/aspect-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aspect-health-privacy-policy.yml
created: '2026-07-17'
description: Aspect Health is a digital health company offering a science-backed program for women managing PCOS (Polycystic Ovary Syndrome). Its PCOS program combines continuous glucose monitoring (CGM), personalized coaching from board-certified health coaches, at-home lab testing for inflammation, hormonal, cardiovascular, and metabolic markers, and the Aida AI dietitian, all delivered through a mobile app. Additional programs cover weight loss, general women's health, and a 21-day check up, with HSA/FSA-eligible plans. Aspect Health is a Techstars-backed company and operates as a consumer (B2C) health platform; it does not currently publish a public developer API, SDK, or MCP server.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aspect-health.png
layout: provider
modified: '2026-07-18'
name: Aspect Health
nav: Providers
network: true
overview: 'Aspect Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Digital Health, Women''s Health, and PCOS.


  Aspect Health''s developer surface includes engineering blog, support, signup flow, and 6 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.69
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aspect-health/aspect-health-2026-07-25T201428.png
security:
- kind: domain-security
  name: Aspect Health Domain Security
  slug: aspect-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: aspect-health
tags:
- Company
- Health
- Digital Health
- Women's Health
- PCOS
- Continuous Glucose Monitoring
- Telehealth
- Nutrition
- Wellness
website: https://aspect-health.com/
---
