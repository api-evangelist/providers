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
  url: https://www.laborup.com/
- group: company
  title: ''
  type: About
  url: https://www.laborup.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.laborup.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.laborup.com/support
- group: operate
  title: ''
  type: ContactUs
  url: https://www.laborup.com/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://app.laborup.com/
- group: start
  title: ''
  type: Login
  url: https://app.laborup.com/
- group: other
  title: ''
  type: CaseStudies
  url: https://www.laborup.com/customers-story
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.termly.io/policy-viewer/policy.html?policyUUID=15229ec3-1a63-4eac-9c3f-834399a63d4d
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.termly.io/policy-viewer/policy.html?policyUUID=29363e10-d504-48af-b31e-4f918336b7cd
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/laborup
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/laborup.us/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/laborup.us/
- group: auth
  href: https://artifacts.apis.io/laborup/security/laborup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/laborup-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/laborup/llms/laborup-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/laborup-llms.txt
- group: commercial
  href: https://artifacts.apis.io/laborup/terms/laborup-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/laborup-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/laborup/privacy/laborup-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/laborup-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/laborup/eligibility/laborup-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/laborup-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/laborup/ai-preferences/laborup-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/laborup-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/laborup/data-license/laborup-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/laborup-data-license.yml
created: '2026-07-17'
description: LaborUp is an AI-powered recruiting platform for American manufacturing, connecting skilled industrial workers — machinists, CNC programmers, welders, and maintenance technicians — with manufacturing employers. The platform combines voice-first AI screening, skills verification, and constraint-aware matching with dedicated recruiter support, and claims 5-10x faster hiring, more than 50% lower cost than traditional staffing agencies, 3x better post-hire retention, and a proprietary network of 25,000+ vetted workers. Founded by Simba Jonga, LaborUp raised $7.74M ($1.935M pre-seed plus a $5.8M seed announced in August 2025) led by NVP with Torch Capital, Threshold, Heartland VC, Daybreak, Westbound, Marketplace Capital, and Market Square Ventures. Early traction is concentrated in the Knoxville, Tennessee manufacturing corridor and in aerospace, shipbuilding, and critical infrastructure. As of July 2026 LaborUp publishes no public API, developer portal, or specification; the product
  is delivered as a hosted web and mobile application.
image: https://cdn.prod.website-files.com/67be24acc21ccb125a227983/67c4a2ea0af4927610366771_Laborup%20Gear%20Logo.svg
layout: provider
modified: '2026-07-19'
name: LaborUp
nav: Providers
network: true
overview: 'LaborUp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Recruiting, Staffing, and Manufacturing.


  LaborUp''s developer surface includes engineering blog, support, signup flow, and 17 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.64
      facet: regulatory
      mean: 18.8
      score: 7.9
      weight: 0.15
    base: 13.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.37
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 11.4
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/laborup/laborup-2026-07-25T224418.png
security:
- kind: domain-security
  name: LaborUp Domain Security
  slug: laborup-domain-security
  summary_line: TLSv1.3 · DMARC
slug: laborup
tags:
- Company
- Software-as-a-Service
- Recruiting
- Staffing
- Manufacturing
- Human Resources
- Workforce
- Hiring
- Artificial Intelligence
- Marketplace
- Skilled Trades
website: https://www.laborup.com/
---
