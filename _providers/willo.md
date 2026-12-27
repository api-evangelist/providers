---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: Willo Agentic Access
  operation_count: 44
  slug: willo-agentic-access
  summary_line: 44 operations · 25 acting
api_count: 1
apis:
- baseURL: https://api.willotalent.com/api/integrations/v2
  baseurl_source: declared
  description: Organisations created under a parent organisation, inheriting its properties but managed independently.
  name: Willo Child Organisations API
  slug: willo-child-organisations-api
- baseURL: https://api.willotalent.com/api/integrations/v2
  baseurl_source: declared
  description: Sub-divisions of the account (shown as "Companies" in the UI), each with its own branding.
  name: Willo Departments API
  slug: willo-departments-api
- baseURL: https://api.willotalent.com/api/integrations/v2
  baseurl_source: declared
  description: Pre-built interview templates and their categories, used to create interviews quickly.
  name: Willo Interview Templates API
  slug: willo-interview-templates-api
- baseURL: https://api.willotalent.com/api/integrations/v2
  baseurl_source: declared
  description: A named set of pre-defined questions a participant answers; typically a "job" in an ATS.
  name: Willo Interviews API
  slug: willo-interviews-api
- baseURL: https://api.willotalent.com/api/integrations/v2
  baseurl_source: declared
  description: Invite, reminder, and success email/SMS templates sent to participants.
  name: Willo Message Templates API
  slug: willo-message-templates-api
- baseURL: https://api.willotalent.com/api/integrations/v2
  baseurl_source: declared
  description: Candidates invited to an interview - no download, login, or authentication required.
  name: Willo Participants API
  slug: willo-participants-api
- baseURL: https://api.willotalent.com/api/integrations/v2
  baseurl_source: declared
  description: Read-only reference data - languages and IDV countries of employment.
  name: Willo Reference API
  slug: willo-reference-api
- baseURL: https://api.willotalent.com/api/integrations/v2
  baseurl_source: declared
  description: Authenticated team members (Owner, Admin, Standard) with access to interviews and participants.
  name: Willo Users API
  slug: willo-users-api
- baseURL: https://api.willotalent.com/api/integrations/v2
  baseurl_source: declared
  description: Notifications posted to a third-party endpoint on new response, stage change, new comment, or new score.
  name: Willo Webhooks API
  slug: willo-webhooks-api
artifact_total: 27
collections:
- collection_type: open
  name: Willo Integration API V2 Child Organisations API
  slug: open-willo-child-organisations-api
- collection_type: open
  name: Willo Integration API V2 Child Organisations Departments API
  slug: open-willo-departments-api
- collection_type: open
  name: Willo Integration API V2 Child Organisations Interview Templates API
  slug: open-willo-interview-templates-api
- collection_type: open
  name: Willo Integration API V2 Child Organisations Interviews API
  slug: open-willo-interviews-api
- collection_type: open
  name: Willo Integration API V2 Child Organisations Message Templates API
  slug: open-willo-message-templates-api
- collection_type: open
  name: Willo Integration API V2 Child Organisations Participants API
  slug: open-willo-participants-api
- collection_type: open
  name: Willo Integration API V2 Child Organisations Reference API
  slug: open-willo-reference-api
- collection_type: open
  name: Willo Integration API V2 Child Organisations Users API
  slug: open-willo-users-api
- collection_type: open
  name: Willo Integration API V2 Child Organisations Webhooks API
  slug: open-willo-webhooks-api
- collection_type: open
  name: Willo Integration API V2
  slug: open-willo
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.willo.video/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/willo/capabilities/willo-capability-edges.yml
  title: Willo Business Capability Map
  type: CapabilityMap
  url: capabilities/willo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/willo/agentic-access/willo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/willo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/willo/security/willo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/willo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/willo/security/willo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/willo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/willo/authentication/willo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/willo-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/willovideo
- group: company
  title: ''
  type: Website
  url: https://www.willo.video/
- group: docs
  title: ''
  type: Documentation
  url: https://documenter.getpostman.com/view/7798010/VUjSEiSn
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.willo.video/
- group: start
  title: ''
  type: SignUp
  url: https://app.willotalent.com/integrations
- group: operate
  title: ''
  type: Support
  url: https://support.willo.video/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.willo.video/
- group: operate
  title: ''
  type: ChangeLog
  url: https://feedback.willo.video/changelog
- group: commercial
  href: https://artifacts.apis.io/willo/plans/willo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/willo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/willo/rate-limits/willo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/willo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/willo/finops/willo-finops.yml
  title: ''
  type: FinOps
  url: finops/willo-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.willo.video/blog
- group: other
  href: https://artifacts.apis.io/willo/compliance/willo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/willo-compliance.yml
created: '2026-07-10'
description: Willo is an asynchronous ("one-way") video interviewing and screening platform that lets teams invite candidates to record answers to pre-defined questions on any browser or device with no downloads, apps, or login required. The Willo Integration API V2 exposes the platform's UI actions as a public REST API so you can embed video interviewing into a job board, ATS, CRM, or staffing platform - managing Departments (Companies), Interviews (jobs and their questions), Participants (candidates) and their video Responses, Message Templates, Users, Webhooks, and Interview Templates. Authentication is by an integration key (API key) from the Willo Integrations page, sent in the Authorization header over HTTPS.
finops:
- has_sources: true
  method: generated
  name: Willo Finops
  primary_unit: ''
  service_category: HR Tech and Recruitment
  slug: willo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/willo.png
layout: provider
modified: '2026-10-06'
name: Willo
nav: Providers
network: true
overview: 'Willo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Child Organisations API, Departments API, Interview Templates API, and 6 more. Tagged areas include Video Interviewing, Recruiting, Human Resources, Applicant Tracking, and Screening.


  The Willo catalog on APIs.io includes 1 Spectral governance ruleset.


  Willo''s developer surface includes authentication, documentation, signup flow, support, changelog, engineering blog, and 13 more developer resources.'
plans:
- name: Willo Plans Pricing
  plan_count: 4
  slug: willo-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 4
  name: Willo Rate Limits
  slug: willo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Willo API Rules
  rule_count: 61
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 3
  slug: willo-rules
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.8
      facet: regulatory
      mean: 18.8
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.02
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 58.8
    developer_ergonomics: 40.7
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 38.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/willo/willo-2026-08-17T082930.png
security:
- kind: authentication
  name: Willo Authentication
  slug: willo-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Willo Domain Security
  slug: willo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Willo Trust Center
  slug: willo-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
slug: willo
tags:
- Video Interviewing
- Recruiting
- Human Resources
- Applicant Tracking
- Screening
- Async Video
website: https://www.willo.video/
---
