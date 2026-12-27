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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 39
  human_in_the_loop: 0
  name: Workable Agentic Access
  operation_count: 82
  slug: workable-agentic-access
  summary_line: 82 operations · 39 acting
api_count: 1
apis:
- description: Read activity-log entries for candidates and jobs (stage moves, comments, evaluations) for audit and integration use cases.
  name: Workable Activities API
  slug: workable-activities-api
- description: Add and read free-form comments and @-mentions on candidate profiles for collaboration with hiring teams.
  name: Workable Comments API
  slug: workable-comments-api
- description: Submit and read interviewer evaluations and scorecards aligned to the job's interview kit.
  name: Workable Evaluations API
  slug: workable-evaluations-api
- description: Trigger and read candidate assessments delivered through Workable's assessment platform (Assessments+).
  name: Workable Assessments API
  slug: workable-assessments-api
- description: List configured disqualification reasons used when rejecting a candidate (not a fit, withdrew, declined offer, hired elsewhere).
  name: Workable Disqualification Reasons API
  slug: workable-disqualification-reasons-api
- description: Manage application form questions per job, including knockout questions and EEO surveys.
  name: Workable Questions API
  slug: workable-questions-api
- description: Subscribe to Workable events (candidate.created, candidate.moved, candidate.hired, candidate.disqualified, member.created) for downstream automation.
  name: Workable Webhooks API
  slug: workable-webhooks-api
- description: Read-only public endpoint that exposes published jobs for embedding job listings on external careers pages without authentication.
  name: Workable Public Jobs API
  slug: workable-public-jobs-api
- baseURL_template: https://{subdomain}.workable.com/spi/v3
  baseurl_source: spec_template
  description: The Accounts API from Workable — 6 operation(s) for accounts.
  name: Workable Accounts API
  slug: workable-accounts-api
- baseURL_template: https://{subdomain}.workable.com/spi/v3
  baseurl_source: spec_template
  description: Create candidates from external sources, retrieve candidate profiles, and update profile data, resumes, cover letters, and source attribution.
  name: Workable Candidates API
  slug: workable-candidates-api
- baseURL_template: https://{subdomain}.workable.com/spi/v3
  baseurl_source: spec_template
  description: Read the company's department list used to scope job postings and reporting.
  name: Workable Departments API
  slug: workable-departments-api
- baseURL_template: https://{subdomain}.workable.com/spi/v3
  baseurl_source: spec_template
  description: The Employees API from Workable — 5 operation(s) for employees.
  name: Workable Employees API
  slug: workable-employees-api
- baseURL_template: https://{subdomain}.workable.com/spi/v3
  baseurl_source: spec_template
  description: Read and create scheduled events (phone screens, interviews) for a candidate, integrated with Workable's calendar sync.
  name: Workable Events API
  slug: workable-events-api
- baseURL_template: https://{subdomain}.workable.com/spi/v3
  baseurl_source: spec_template
  description: Create, read, update, and publish job postings. Jobs are the core organizing entity in Workable; pipelines, candidates, members, and activities are scoped to a job shortcode.
  name: Workable Jobs API
  slug: workable-jobs-api
- baseURL_template: https://{subdomain}.workable.com/spi/v3
  baseurl_source: spec_template
  description: Manage Workable team members, recruiter accounts, and the per-job collaborators (hiring managers, interviewers, reviewers).
  name: Workable Members API
  slug: workable-members-api
- baseURL_template: https://{subdomain}.workable.com/spi/v3
  baseurl_source: spec_template
  description: Generate and track offers including templates, compensation breakdowns, and offer letter PDFs.
  name: Workable Offers API
  slug: workable-offers-api
- baseURL_template: https://{subdomain}.workable.com/spi/v3
  baseurl_source: spec_template
  description: Manage external agency recruiters who can submit candidates against Workable jobs.
  name: Workable Recruiters API
  slug: workable-recruiters-api
- baseURL_template: https://{subdomain}.workable.com/spi/v3
  baseurl_source: spec_template
  description: The Requisitions API from Workable — 4 operation(s) for requisitions.
  name: Workable Requisitions API
  slug: workable-requisitions-api
- baseURL_template: https://{subdomain}.workable.com/spi/v3
  baseurl_source: spec_template
  description: Read pipeline stages configured for a job and move candidates between stages (sourced, applied, phone screen, interview, offer, hired).
  name: Workable Stages API
  slug: workable-stages-api
- baseURL_template: https://{subdomain}.workable.com/spi/v3
  baseurl_source: spec_template
  description: The Subscriptions API from Workable — 2 operation(s) for subscriptions.
  name: Workable Subscriptions API
  slug: workable-subscriptions-api
- baseURL_template: https://{subdomain}.workable.com/spi/v3
  baseurl_source: spec_template
  description: The Custom Attributes API from Workable, for custom attributes.
  name: Workable Custom Attributes API
  slug: workable-custom-attributes-api
- baseURL_template: https://{subdomain}.workable.com/spi/v3
  baseurl_source: spec_template
  description: The Review Cycles API from Workable, for review cycles.
  name: Workable Review Cycles API
  slug: workable-review-cycles-api
- baseURL_template: https://{subdomain}.workable.com/spi/v3
  baseurl_source: spec_template
  description: The Time Off API from Workable, for time off.
  name: Workable Time Off API
  slug: workable-time-off-api
- baseURL_template: https://{subdomain}.workable.com/spi/v3
  baseurl_source: spec_template
  description: The Time Tracking API from Workable, for time tracking.
  name: Workable Time Tracking API
  slug: workable-time-tracking-api
artifact_total: 58
collections:
- collection_type: open
  name: Workable Accounts API
  slug: open-workable-accounts-api
- collection_type: open
  name: Workable Accounts Candidates API
  slug: open-workable-candidates-api
- collection_type: open
  name: Workable Accounts CustomAttributes API
  slug: open-workable-customattributes-api
- collection_type: open
  name: Workable Accounts Departments API
  slug: open-workable-departments-api
- collection_type: open
  name: Workable Accounts Employees API
  slug: open-workable-employees-api
- collection_type: open
  name: Workable Accounts Events API
  slug: open-workable-events-api
- collection_type: open
  name: Workable Accounts Jobs API
  slug: open-workable-jobs-api
- collection_type: open
  name: Workable Accounts Members API
  slug: open-workable-members-api
- collection_type: open
  name: Workable Accounts Offers API
  slug: open-workable-offers-api
- collection_type: open
  name: Workable Accounts Recruiters API
  slug: open-workable-recruiters-api
- collection_type: open
  name: Workable Accounts Requisitions API
  slug: open-workable-requisitions-api
- collection_type: open
  name: Workable Accounts Stages API
  slug: open-workable-stages-api
- collection_type: open
  name: Workable Accounts Subscriptions API
  slug: open-workable-subscriptions-api
- collection_type: open
  name: Workable Accounts TimeOff API
  slug: open-workable-timeoff-api
- collection_type: open
  name: Workable Accounts TimeTracking API
  slug: open-workable-timetracking-api
- collection_type: open
  name: Workable API
  slug: open-workable
common:
- group: design
  href: https://artifacts.apis.io/workable/rules/workable-rules.yml
  title: ''
  type: Spectral
  url: rules/workable-rules.yml
- group: design
  href: https://artifacts.apis.io/workable/vocabulary/workable-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/workable-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/workable/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.workable.com/security
- group: design
  href: https://artifacts.apis.io/workable/conformance/workable-conformance.yml
  title: ''
  type: Conformance
  url: conformance/workable-conformance.yml
- group: agent
  href: https://artifacts.apis.io/workable/well-known/workable-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/workable-well-known.yml
- group: other
  href: https://artifacts.apis.io/workable/hosts/workable-hosts.yml
  title: ''
  type: Hosts
  url: hosts/workable-hosts.yml
- group: build
  href: https://artifacts.apis.io/workable/integrations/workable-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/workable-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/workable/vendors/workable-vendors.yml
  title: ''
  type: Vendors
  url: vendors/workable-vendors.yml
- group: build
  href: https://artifacts.apis.io/workable/packages/workable-packages.yml
  title: ''
  type: SDKs
  url: packages/workable-packages.yml
- group: build
  href: https://artifacts.apis.io/workable/packages/workable-packages.yml
  title: ''
  type: Packages
  url: packages/workable-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.workable.com/security
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.workable.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://www.workable.com/developers/partner-program/hris-onboarding
- group: other
  href: https://artifacts.apis.io/workable/capabilities/workable-capability-edges.yml
  title: Workable Business Capability Map
  type: CapabilityMap
  url: capabilities/workable-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/workable/agentic-access/workable-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/workable-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/workable/security/workable-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/workable-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/workable/security/workable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workable-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/workable/authentication/workable-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workable-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/workable-software
- group: company
  title: ''
  type: Website
  url: https://www.workable.com/
- group: docs
  title: ''
  type: Documentation
  url: https://workable.readme.io/
- group: docs
  title: ''
  type: APIReference
  url: https://workable.readme.io/reference
- group: commercial
  title: ''
  type: Pricing
  url: https://www.workable.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.workable.com/login
- group: operate
  title: ''
  type: StatusPage
  url: https://status.workable.com/
- group: company
  title: ''
  type: Blog
  url: https://resources.workable.com/
- group: operate
  title: ''
  type: Support
  url: https://help.workable.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Workable
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.workable.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.workable.com/terms
- group: commercial
  href: https://artifacts.apis.io/workable/plans/workable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/workable-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/workable/rate-limits/workable-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/workable-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/workable/finops/workable-finops.yml
  title: ''
  type: FinOps
  url: finops/workable-finops.yml
- group: commercial
  href: https://artifacts.apis.io/workable/terms/workable-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/workable-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/workable/compliance/workable-compliance.yml
  title: ''
  type: Attestations
  url: compliance/workable-compliance.yml
- group: other
  href: https://artifacts.apis.io/workable/eligibility/workable-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/workable-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/workable/ai-preferences/workable-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/workable-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/workable/data-license/workable-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/workable-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/workable/workable-jobs-grok-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.workable.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://workable.com/.well-known/agent-skills/index.json
created: '2026-05-08'
description: Workable is an end-to-end hiring platform with ATS, AI sourcing, employer branding, video interviewing, assessments, and HR. The Workable REST API (v3) exposes jobs, candidates, stages, members, departments, custom attributes, offers, assessments, and webhooks.
features:
- REST API v3 with bearer-token authentication
- Workable subdomain-scoped base URL (https://{subdomain}.workable.com/spi/v3/)
- Standard plan from $299/month, Premier $599/month, Enterprise $719/month
- 20% annual discount on all paid plans
- Texting+, Video Interviews+, Assessments+ available as Standard add-ons
- Webhooks for candidate, member, and stage events
- AI sourcing and employer-branding integrated alongside ATS
- Public jobs feed for embedding on external careers pages
finops:
- has_sources: true
  method: generated
  name: Workable Finops
  primary_unit: ''
  service_category: HR
  slug: workable-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/workable.png
layout: provider
modified: '2026-05-08'
name: Workable
nav: Providers
network: true
overview: 'Workable publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Accounts API, Candidates API, Departments API, and 21 more. Tagged areas include Human Resources, Applicant Tracking, Recruiting, Sourcing, and Video Interviews.


  The Workable catalog on APIs.io includes 1 Spectral governance ruleset.


  Workable''s developer surface includes getting-started guide, authentication, documentation, API reference, pricing, engineering blog, support, and 35 more developer resources.'
plans:
- name: Workable Plans Pricing
  plan_count: 7
  slug: workable-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 3
  name: Workable Rate Limits
  slug: workable-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Workable API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: workable-rules
score:
  band: strong
  composite: 55.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.73
      facet: regulatory
      mean: 18.8
      score: 37.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.02
  coverage:
    artifact_dirs: 33
    catalog_earned: 38.8
    catalog_earned_first_party: 0.0
    catalog_gap: 76.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 52.6
    developer_ergonomics: 59.9
    discoverability: 66.1
    operational_transparency: 35.7
  previous_composite: 55.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 37.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/workable/workable-2026-06-20T201548.png
security:
- kind: authentication
  name: Workable Authentication
  slug: workable-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Workable Domain Security
  slug: workable-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Workable Trust Center
  slug: workable-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, GDPR
skill_count: 2
skills:
- name: workable-process-offer
  slug: workable-process-offer
  url: https://artifacts.apis.io/workable/skills/workable-process-offer.md
- name: workable-requisition-create-and-approve
  slug: workable-requisition-create-and-approve
  url: https://artifacts.apis.io/workable/skills/workable-requisition-create-and-approve.md
slug: workable
tags:
- Human Resources
- Applicant Tracking
- Recruiting
- Sourcing
- Video Interviews
- Assessment
- Software-as-a-Service
website: https://www.workable.com/
---
