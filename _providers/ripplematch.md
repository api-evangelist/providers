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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/ripplematch/security/ripplematch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ripplematch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ripplematch.com
- group: company
  title: ''
  type: Blog
  url: https://ripplematch.com/career-advice
- group: start
  title: ''
  type: SignUp
  url: https://app.ripplematch.com/v2/login/register
- group: start
  title: ''
  type: Login
  url: https://app.ripplematch.com/v2/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.ripplematch.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.ripplematch.com/v2/public/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:support@ripplematch.com
- group: agent
  href: https://artifacts.apis.io/ripplematch/llms/ripplematch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ripplematch-llms.txt
created: '2026-07-17'
description: RippleMatch is an AI-powered early-career recruiting platform that matches college students and recent graduates with internships and entry-level jobs based on their background, skills, and career goals rather than mass applications. For employers it offers "Campus OS", an all-in-one recruiting operating system for sourcing, skills validation, and campus event management, and it transfers matched candidates into most major applicant tracking systems (Greenhouse, Workday, Lever, SmartRecruiters, BambooHR). RippleMatch was surfaced as a portfolio company of Bullpen Capital and profiled in the API Evangelist network. As of this enrichment pass the company publishes no public developer portal, API reference, OpenAPI specification, SDKs, or webhook/event surface; its integrations are one-way ATS data transfers rather than an openly documented API.
image: https://8139278.fs1.hubspotusercontent-na1.net/hubfs/8139278/RippleMatch%20Logo%20Square%20-%202024%20Onwards.png
layout: provider
modified: '2026-07-21'
name: RippleMatch
nav: Providers
network: true
overview: 'RippleMatch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recruiting, Hiring, Early Career, and Job Matching.


  RippleMatch''s developer surface includes engineering blog, signup flow, support, and 6 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 18.8
      score: 11.9
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.45
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.4
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ripplematch/ripplematch-2026-09-02T153849.png
security:
- kind: domain-security
  name: RippleMatch Domain Security
  slug: ripplematch-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ripplematch
tags:
- Company
- Recruiting
- Hiring
- Early Career
- Job Matching
- Campus Recruiting
- Talent Acquisition
- Human Resources
website: https://ripplematch.com
---
