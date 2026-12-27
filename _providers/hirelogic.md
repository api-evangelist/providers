---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/hirelogic/security/hirelogic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hirelogic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hirelogic.com/
- group: company
  title: ''
  type: Blog
  url: https://hirelogic.com/insights/
- group: company
  title: ''
  type: BlogRSS
  url: https://hirelogic.com/feed/
- group: start
  title: ''
  type: SignUp
  url: https://app.hirelogic.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.hirelogic.com/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hirelogic.com/info/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hirelogic.com/info/privacy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hirelogic-co/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/hirelogicnow
- group: operate
  title: ''
  type: Support
  url: https://support.hirelogic.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.hirelogic.com/
- group: auth
  href: https://artifacts.apis.io/hirelogic/conformance/hirelogic-conformance.yml
  title: ''
  type: Compliance
  url: conformance/hirelogic-conformance.yml
- group: design
  href: https://artifacts.apis.io/hirelogic/conformance/hirelogic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hirelogic-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hirelogic/llms/hirelogic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hirelogic-llms.txt
- group: commercial
  href: https://artifacts.apis.io/hirelogic/plans/hirelogic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hirelogic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hirelogic/rate-limits/hirelogic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hirelogic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hirelogic/terms/hirelogic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hirelogic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hirelogic/privacy/hirelogic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hirelogic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hirelogic/eligibility/hirelogic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hirelogic-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/hirelogic/data-license/hirelogic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hirelogic-data-license.yml
coverage:
  checked: '2026-08-22'
  detail: 'HireLogic, Inc. sells AI interview intelligence purely as an end-user SaaS app: /developers, /api and /docs all 404 on hirelogic.com, its only API host api.hirelogic.com is a private AWS API Gateway that 403s every anonymous request, and its ATS connectivity is consumed from the Merge unified API rather than exposed as one.'
  evidence:
  - status: 404
    url: https://hirelogic.com/developers
  - status: 404
    url: https://hirelogic.com/api
  - status: 403
    url: https://api.hirelogic.com/openapi.json
  - status: 404
    url: https://hirelogic.com/llms.txt
  - status: 200
    url: https://support.hirelogic.com/integrations
  reason: no-developer-program
  state: none
created: '2026-08-22'
description: 'HireLogic, Inc. is a US (Great Falls, Virginia) HR-technology company building an AI interview intelligence platform for staffing, recruiting and in-house talent teams. Its AI joins video, phone and in-person interviews to produce automated interview notes, transcripts, structured candidate summaries, topic highlights and hiring-signal analytics, so recruiters stop hand-writing notes and hiring managers can compare candidates on evidence rather than recall. The product surface includes instant interview insights, an interview chatbot for querying past interviews, intake-call insights, smart resume analysis and ranking, automated AI interviews, recruiting-team analytics, and a mobile companion app for in-person interviews. It integrates with Zoom, Microsoft Teams and Google Meet, and connects to applicant tracking systems through the Merge unified API as a consumer of that service. HireLogic raised a $4M seed round in 2022. It is delivered strictly as an end-user SaaS product:
  as of this profile the company publishes no public API, developer portal, SDK, or machine-readable contract.'
image: https://hirelogic.com/wp-content/uploads/Hirelogic_icon.png
layout: provider
modified: '2026-08-22'
name: HireLogic
nav: Providers
network: true
overview: 'HireLogic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, Recruiting, Talent Acquisition, and Interview Intelligence.


  HireLogic''s developer surface includes engineering blog, signup flow, support, and 18 more developer resources.'
plans:
- name: HireLogic Plans Pricing
  plan_count: 0
  slug: hirelogic-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: HireLogic Rate Limits
  slug: hirelogic-rate-limits
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.69
      facet: regulatory
      mean: 18.8
      score: 23.4
      weight: 0.15
    base: 15.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.33
  coverage:
    artifact_dirs: 16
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 16.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hirelogic/hirelogic-2026-09-02T145737.png
security:
- kind: domain-security
  name: HireLogic Domain Security
  slug: hirelogic-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hirelogic
tags:
- Company
- Human Resources
- Recruiting
- Talent Acquisition
- Interview Intelligence
- Artificial Intelligence
- Transcription
- Staffing
- Conversation Intelligence
website: https://hirelogic.com/
---
