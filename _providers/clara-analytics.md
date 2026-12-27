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
  href: https://artifacts.apis.io/clara-analytics/security/clara-analytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clara-analytics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://claraanalytics.com/
- group: company
  title: ''
  type: About
  url: https://claraanalytics.com/about/
- group: other
  title: ''
  type: Products
  url: https://claraanalytics.com/platform-products/
- group: company
  title: ''
  type: Blog
  url: https://claraanalytics.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://claraanalytics.com/feed/
- group: company
  title: ''
  type: News
  url: https://claraanalytics.com/news/
- group: operate
  title: ''
  type: PressReleases
  url: https://claraanalytics.com/press-releases/
- group: other
  title: ''
  type: CaseStudies
  url: https://claraanalytics.com/case-studies/
- group: operate
  title: ''
  type: Support
  url: https://claraanalytics.com/contact-us/
- group: start
  title: ''
  type: Demo
  url: https://claraanalytics.com/demo/
- group: company
  title: ''
  type: Partners
  url: https://claraanalytics.com/partnerships/
- group: other
  title: ''
  type: Marketplace
  url: https://marketplace.guidewire.com/product/clara-analytics-claratyai-claimcenter/01t3n00000GfLKHAA3
- group: start
  title: ''
  type: CustomerPortal
  url: https://portal.claraanalytics.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://claraanalytics.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://claraanalytics.com/privacy-policy/
- group: design
  href: https://artifacts.apis.io/clara-analytics/conformance/clara-analytics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clara-analytics-conformance.yml
- group: auth
  href: https://artifacts.apis.io/clara-analytics/conformance/clara-analytics-conformance.yml
  title: ''
  type: Compliance
  url: conformance/clara-analytics-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clara-analytics/llms/clara-analytics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clara-analytics-llms.txt
- group: commercial
  href: https://artifacts.apis.io/clara-analytics/terms/clara-analytics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clara-analytics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clara-analytics/privacy/clara-analytics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clara-analytics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clara-analytics/eligibility/clara-analytics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clara-analytics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clara-analytics/ai-preferences/clara-analytics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clara-analytics-ai-preferences.yml
coverage:
  checked: '2026-08-09'
  detail: CLARA markets "pre-built APIs for simple integration" on six product pages but publishes no developer site of its own — docs.claraanalytics.com is a dangling CNAME to an unclaimed Document360 project that answers HTTP 200 with "Sorry! This project does not exist." for every path, api.claraanalytics.com answers nginx 404 for every unauthenticated path, and the only integration surface CLARA actually publishes is the Built-by-Guidewire CLARAty.ai listing inside the Guidewire Marketplace.
  evidence:
  - status: 200
    url: https://docs.claraanalytics.com/
  - status: 404
    url: https://api.claraanalytics.com/openapi.json
  - status: 404
    url: https://claraanalytics.com/llms.txt
  - status: 200
    url: https://marketplace.guidewire.com/product/clara-analytics-claratyai-claimcenter/01t3n00000GfLKHAA3
  reason: marketplace-only
  state: gated
created: '2026-08-09'
description: CLARA Analytics is an AI-as-a-service provider for casualty insurance claims, serving carriers, MGAs/MGUs, reinsurers, third-party administrators and self-insured organizations. Its CLARAty.ai platform applies document intelligence, natural language processing, image recognition and predictive models to medical notes, legal demand packages, bills and other claim documents across workers' compensation, auto and general liability, with products for triage, fraud detection, litigation risk, treatment and provider selection, Medicare Secondary Payer compliance, and industry benchmarking. CLARA markets pre-built APIs for integration with RMIS and core claims systems and ships a Built-by-Guidewire integration for ClaimCenter through the Guidewire Marketplace, but publishes no public developer portal, API reference, or machine-readable specification.
image: https://claraanalytics.com/wp-content/uploads/2023/02/cropped-clara-favicon-192x192.png
layout: provider
modified: '2026-08-09'
name: CLARA Analytics
nav: Providers
network: true
overview: 'CLARA Analytics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Claims, and Artificial Intelligence.


  CLARA Analytics'' developer surface includes engineering blog, product news, support, and 20 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.11
      facet: regulatory
      mean: 16.6
      score: 15.9
      weight: 0.15
    base: 16.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.43
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 16.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clara-analytics/clara-analytics-2026-09-02T145055.png
security:
- kind: domain-security
  name: CLARA Analytics Domain Security
  slug: clara-analytics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clara-analytics
tags:
- Company
- Insurance
- Insurtech
- Claims
- Artificial Intelligence
- Machine Learning
- Document Intelligence
- Analytics
- Fraud Prevention
- Workers Compensation
- Casualty
website: https://claraanalytics.com/
---
