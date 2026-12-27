---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: Creates, manages, and retrieves on-demand and live video interviews, including structured interview guides, candidate invitations, and recorded responses. Exposed to customers and certified ATS partne
  name: HireVue Video Interviewing API
  slug: video-interviewing
- description: Provisions and scores HireVue assessments including skill validation, assessment builder, virtual job tryouts, game-based assessments, technical coding assessments, and language proficiency tests.
  name: HireVue Assessments API
  slug: assessments
- description: Automated interview scheduling and coordination across candidate and interviewer calendars. Supports self-scheduling links, panel scheduling, and rescheduling flows.
  name: HireVue Coordinate (Scheduling) API
  slug: coordinate-scheduling
- description: Agentic AI surface that engages candidates conversationally, conducts structured screening, and routes qualified applicants into interview and assessment workflows.
  name: HireVue AI Hiring Agent
  slug: ai-hiring-agent
- description: SMS and chat-based candidate engagement, text recruiting, and Match and Apply flows that move candidates from interest to application.
  name: HireVue Text Recruiting / Match and Apply
  slug: text-automation
- description: Analytics product that aggregates interview, assessment, and pipeline data into reporting and hiring science insights.
  name: HireVue Interview Insights
  slug: interview-insights
- description: Server-to-server event delivery covering interview lifecycle, assessment completion, scheduling events, and candidate status changes.
  name: HireVue Webhooks
  slug: webhooks
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/hirevue/plans/hirevue-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hirevue-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hirevue/rate-limits/hirevue-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hirevue-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hirevue/finops/hirevue-finops.yml
  title: ''
  type: FinOps
  url: finops/hirevue-finops.yml
- group: auth
  href: https://artifacts.apis.io/hirevue/security/hirevue-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hirevue-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hirevue/security/hirevue-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hirevue-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.hirevue.com/blog
- group: company
  title: ''
  type: Website
  url: https://www.hirevue.com
- group: other
  title: ''
  type: Platform
  url: https://www.hirevue.com/platform
- group: other
  title: ''
  type: Developer
  url: https://developer.hirevue.com
- group: build
  title: ''
  type: Integrations
  url: https://www.hirevue.com/integrations
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hirevue/
created: '2026-05-23'
description: HireVue is an AI-driven hiring platform built around video interviewing, conversational AI, structured assessments, automated scheduling, and an AI Hiring Agent. The platform plugs into the major ATS systems (Workday, SAP SuccessFactors, Oracle/Taleo, iCIMS, Greenhouse, SmartRecruiters, PageUp, Cornerstone, Avature, Oleeo, BrassRing) and exposes REST APIs and webhooks to customers and certified partners via the HireVue developer portal at developer.hirevue.com. At the time of this profile the public developer portal was not responding to crawl, so APIs are listed at the product/capability level and the developer portal URL is captured as the canonical reference.
finops:
- has_sources: false
  method: generated
  name: HireVue Finops
  primary_unit: ''
  service_category: API
  slug: hirevue-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hirevue.png
layout: provider
modified: '2026-05-23'
name: HireVue
nav: Providers
network: true
overview: 'HireVue is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Video Interviewing, Assessment, AI Hiring, Scheduling, and Conversational AI.


  HireVue''s developer surface includes engineering blog and 10 more developer resources.'
plans:
- name: HireVue Plans Pricing
  plan_count: 1
  slug: hirevue-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 2
  name: HireVue Rate Limits
  slug: hirevue-rate-limits
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.62
      facet: regulatory
      mean: 18.8
      score: 8.0
      weight: 0.15
    base: 11.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.66
  coverage:
    artifact_dirs: 8
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 71.4
    operational_transparency: 4.8
  previous_composite: 9.7
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hirevue/hirevue-2026-06-20T182756.png
security:
- kind: domain-security
  name: HireVue Domain Security
  slug: hirevue-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: HireVue Trust Center
  slug: hirevue-trust-center
  summary_line: SOC 2, ISO 27001, FedRAMP, GDPR
slug: hirevue
tags:
- Video Interviewing
- Assessment
- AI Hiring
- Scheduling
- Conversational AI
- Human Resources
- Recruiting
website: https://www.hirevue.com
---
