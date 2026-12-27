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
  href: https://artifacts.apis.io/twill/security/twill-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/twill-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.withtwill.com/
- group: start
  title: ''
  type: Login
  url: https://app.withtwill.com
- group: start
  title: ''
  type: SignUp
  url: https://app.withtwill.com/apply
- group: commercial
  title: ''
  type: Pricing
  url: https://www.withtwill.com/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cdn.prod.website-files.com/657cbb06b30c55d98cc97f92/662047e24682cc2afb0e4e4d_Twill%20Terms%20of%20Service.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cdn.prod.website-files.com/657cbb06b30c55d98cc97f92/6620480e06d70bc882b3e8b8_Twill%20Privacy%20Policy.pdf
- group: agent
  href: https://artifacts.apis.io/twill/llms/twill-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/twill-llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/withtwill/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/withTwill
- group: other
  title: ''
  type: Podcast
  url: https://www.withtwill.com/call-hr
- group: commercial
  href: https://artifacts.apis.io/twill/terms/twill-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/twill-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/twill/privacy/twill-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/twill-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/twill/eligibility/twill-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/twill-eligibility.yml
created: '2026-07-17'
description: Twill is a referral-based recruiting platform with the tagline "talent recommended talent." It makes hiring easier and faster by having a network of more than 50,000 vetted, experienced professionals across engineering, product, sales, and growth recommend their peers and friends for open roles, producing warm introductions to passive candidates instead of recruiter cold outreach. Twill advertises an average 22-day time to hire, a 90-day retention guarantee on placements, flat-fee pricing, and intelligent matching built in partnership with MIT's Generative AI Lab. The company is backed by Bloomberg Beta and does not currently publish a public developer API or API documentation; api.withtwill.com serves its private platform backend.
image: https://cdn.prod.website-files.com/680a64b9f6b1ff2215e7d2a2/681874af9e1a61b4befe63c5_Twill%20Logo%20mark%20-%201024_1024_no%20background.jpg
layout: provider
modified: '2026-07-21'
name: Twill
nav: Providers
network: true
overview: 'Twill is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recruiting, Hiring, Talent, and Referrals.


  Twill''s developer surface includes signup flow, pricing, and 12 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.72
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/twill/twill-2026-09-02T164618.png
security:
- kind: domain-security
  name: Twill Domain Security
  slug: twill-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: twill
tags:
- Company
- Recruiting
- Hiring
- Talent
- Referrals
- HR Technology
website: https://www.withtwill.com/
---
