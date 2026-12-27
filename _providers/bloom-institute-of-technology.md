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
  href: https://artifacts.apis.io/bloom-institute-of-technology/security/bloom-institute-of-technology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloom-institute-of-technology-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bloomtech.com
- group: company
  title: ''
  type: Blog
  url: https://www.bloomtech.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bloomtech.com/tuition/options
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bloomtech.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bloomtech.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://app.bloomtech.com/apply
- group: start
  title: ''
  type: Login
  url: https://bloomtech.okta.com
- group: operate
  title: ''
  type: Support
  url: https://www.bloomtech.com/contact-us
- group: commercial
  href: https://artifacts.apis.io/bloom-institute-of-technology/terms/bloom-institute-of-technology-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloom-institute-of-technology-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloom-institute-of-technology/privacy/bloom-institute-of-technology-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bloom-institute-of-technology-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bloom-institute-of-technology/eligibility/bloom-institute-of-technology-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloom-institute-of-technology-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bloom-institute-of-technology/ai-preferences/bloom-institute-of-technology-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bloom-institute-of-technology-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bloom-institute-of-technology/data-license/bloom-institute-of-technology-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloom-institute-of-technology-data-license.yml
created: '2026-07-17'
description: Bloom Institute of Technology (formerly Lambda School) is an online coding bootcamp founded in 2017 that trains learners for AI-driven tech careers through part-time and full-time programs in Full Stack Web Development, Backend Development, and Data Science, plus corporate "AI for Developer Productivity" training. It is known for its income-share and deferred-tuition model ($0 upfront with a job-contingent payment plan) and a tuition-refund guarantee. The company reports 4,000+ graduates since 2017. It is a venture-backed consumer education company (backed by GV) and is tracked in the API Evangelist network as a company profile; it does not currently publish a public developer API surface.
image: https://cdn.prod.website-files.com/613baa7ad4f394142e65cb73/63052986d3eeaf5b3312dff9_home_opengraph.jpg
layout: provider
modified: '2026-07-18'
name: Bloom Institute of Technology
nav: Providers
network: true
overview: 'Bloom Institute of Technology is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Education, Coding Bootcamp, and EdTech.


  Bloom Institute of Technology''s developer surface includes engineering blog, pricing, signup flow, support, and 10 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.98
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bloom-institute-of-technology/bloom-institute-of-technology-2026-07-25T203357.png
security:
- kind: domain-security
  name: Bloom Institute of Technology Domain Security
  slug: bloom-institute-of-technology-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bloom-institute-of-technology
tags:
- Company
- Consumer
- Education
- Coding Bootcamp
- EdTech
- Developer Training
- Data Science
- Careers
website: https://www.bloomtech.com
---
