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
  href: https://artifacts.apis.io/safelyyou/security/safelyyou-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/safelyyou-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.safely-you.com/
- group: company
  title: ''
  type: About
  url: https://www.safely-you.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://www.safely-you.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.safely-you.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.safely-you.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.safely-you.com/privacy-policy/
- group: auth
  title: ''
  type: SecurityStatement
  url: https://www.safely-you.com/security-statement/
- group: start
  title: ''
  type: SignUp
  url: https://www.safely-you.com/demo-request/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/safelyyou/
- group: commercial
  href: https://artifacts.apis.io/safelyyou/terms/safelyyou-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/safelyyou-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/safelyyou/privacy/safelyyou-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/safelyyou-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/safelyyou/eligibility/safelyyou-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/safelyyou-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/safelyyou/data-license/safelyyou-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/safelyyou-data-license.yml
created: '2026-07-17'
description: SafelyYou is an ambient-AI platform for senior living communities that reduces falls, reveals resident risk, and surfaces operational and staffing insights without requiring residents to wear devices. Its computer-vision system detects and reviews fall incidents, and the broader product suite spans Safety AI for fall detection, Staffing AI for labor allocation and care tracking, Wellness AI for resident well-being, the Halo next-generation eCall system, and Guardian hardware sensors. SafelyYou reports serving over 1,000 communities and 50,000 residents, with outcomes including roughly 45% fall reduction and longer length of stay. The company integrates with senior-living EHR and eCall systems (Yardi, ALIS, PointClickCare and others) and offers SSO, but publishes no public developer API, SDK, or developer portal. This profile was surfaced as a portfolio company of DCVC and enriched by the API Evangelist pipeline.
image: https://www.safely-you.com/wp-content/uploads/2025/08/sy-social-share-scaled.jpg
layout: provider
modified: '2026-07-21'
name: SafelyYou
nav: Providers
network: true
overview: 'SafelyYou is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Senior Living, Senior Care, Fall Detection, and Ambient AI.


  SafelyYou''s developer surface includes engineering blog, support, signup flow, and 11 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.43
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/safelyyou/safelyyou-2026-09-02T154251.png
security:
- kind: domain-security
  name: SafelyYou Domain Security
  slug: safelyyou-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: safelyyou
tags:
- Company
- Senior Living
- Senior Care
- Fall Detection
- Ambient AI
- Computer Vision
- Healthcare
- Aging
- Staffing
- Wellness
website: https://www.safely-you.com/
---
