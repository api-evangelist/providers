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
  href: https://artifacts.apis.io/chatter-research/security/chatter-research-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chatter-research-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chatterresearch.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.help.chatterresearch.com/
- group: operate
  title: ''
  type: Support
  url: https://www.chatterresearch.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.chatterresearch.com/blog/
- group: start
  title: ''
  type: SignUp
  url: https://www.chatterresearch.com/demo/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chatterresearch.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.chatterresearch.com/terms-of-use/
- group: commercial
  href: https://artifacts.apis.io/chatter-research/terms/chatter-research-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chatter-research-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chatter-research/privacy/chatter-research-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chatter-research-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chatter-research/eligibility/chatter-research-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chatter-research-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chatter-research/ai-preferences/chatter-research-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chatter-research-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chatter-research/data-license/chatter-research-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chatter-research-data-license.yml
created: '2026-07-17'
description: Chatter Research (now Chatter by Stingray) is a customer feedback and experience management platform built for modern retailers. It engages shoppers in AI-driven conversational text-message and QR-code surveys that deliver higher response rates and real-time feedback, then uses the Stingray-Chatter AI (trained on 7000+ retail topics) to categorize free-text replies into topics and sentiment. Role-based dashboards surface NPS/CSAT, benchmarks, topic explorers, and NPS boosters so store teams can save lost sales, drive loyalty enrollment, and generate online reviews. Founded in 2016 and acquired by Stingray, the company is a former 500 Global portfolio company. The product is a SaaS dashboard with a help center and CSV data exports; it publishes no public developer API at this time.
image: https://www.chatterresearch.com/wp-content/uploads/2022/08/Chatter_by_Stingray_Main_featured_image-3.webp
layout: provider
modified: '2026-07-18'
name: Chatter Research
nav: Providers
network: true
overview: 'Chatter Research is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Customer Feedback, Customer Experience, Surveys, and Voice of Customer.


  Chatter Research''s developer surface includes documentation, support, engineering blog, signup flow, and 9 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 16.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.61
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
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.6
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
screenshot: https://apis.io/screenshots/chatter-research/chatter-research-2026-07-25T205123.png
security:
- kind: domain-security
  name: Chatter Research Domain Security
  slug: chatter-research-domain-security
  summary_line: TLSv1.3 · DMARC
slug: chatter-research
tags:
- Company
- Customer Feedback
- Customer Experience
- Surveys
- Voice of Customer
- Retail
- NPS
- Sentiment Analysis
website: https://chatterresearch.com
---
