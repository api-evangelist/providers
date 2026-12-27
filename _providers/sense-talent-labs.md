---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://partner-api.sensehq.com/v1
  baseurl_source: declared
  description: An interview or a meeting with a Candidate or Contact.
  name: Sense Talent Labs Appointment API
  phrasing_intents:
  - id: post_appointments
    intent: Upsert appointment records
    question: How do I create or update appointment records in Sense from my ATS?
  - id: get_appointments
    intent: Get an appointment
    question: How do I look up one appointment by its ID?
  - id: patch_appointments
    intent: Update an appointment
    question: How do I move an appointment to another day?
  - id: get_appointments_possible_values
    intent: List valid values for an appointment field
    question: What values can an appointment field accept?
  - id: put_appointments_possible_values
    intent: Update valid values for an appointment field
    question: How do I sync my ATS dropdown options with appointment fields?
  phrasing_ops: 5
  slug: sense-talent-labs-appointment-api
- baseURL: https://partner-api.sensehq.com/v1
  baseurl_source: declared
  description: Authenticate using client credentials to obtain a Bearer access_token.
  name: Sense Talent Labs Authentication API
  phrasing_intents:
  - id: postTokenAuthorizer
    intent: Get an access token with client credentials
    question: How do I get a bearer access token for the Sense API?
  phrasing_ops: 1
  slug: sense-talent-labs-authentication-api
- baseURL: https://partner-api.sensehq.com/v1
  baseurl_source: declared
  description: A person seeking a job.
  name: Sense Talent Labs Candidate API
  phrasing_intents:
  - id: post_candidates
    intent: Upsert a candidate
    question: How do I sync a new candidate from my ATS into Sense?
  - id: get_candidates
    intent: Get a candidate's details
    question: What are the details of a specific candidate?
  - id: patch_candidates
    intent: Update a candidate
    question: How do I update a candidate's skills or status?
  - id: get_candidates_possible_values
    intent: List dropdown values for a candidate field
    question: What values can a candidate field take in the dropdown?
  - id: put_candidates_possible_values
    intent: Update dropdown values for a candidate field
    question: How do I change the dropdown options on a candidate field?
  - id: post_candidates_resume
    intent: Upload a candidate's resume
    question: How do I upload a candidate's resume?
  phrasing_ops: 6
  slug: sense-talent-labs-candidate-api
- baseURL: https://partner-api.sensehq.com/v1
  baseurl_source: declared
  description: The credential and or certificate of Candidate, or as required by a Job.
  name: Sense Talent Labs Certification API
  phrasing_intents:
  - id: post_certifications
    intent: Upsert certification records
    question: How do I sync certification data from my ATS into Sense?
  - id: get_certifications
    intent: Get a certification record
    question: What are the details of one certification?
  - id: patch_certifications
    intent: Update a certification record
    question: Can I change the status or comments on a certification?
  - id: get_certifications_possible_values
    intent: List possible values for a certification field
    question: What values can a certification field take?
  - id: put_certifications_possible_values
    intent: Update possible values for a certification field
    question: Can I change the dropdown options on a certification field?
  phrasing_ops: 5
  slug: sense-talent-labs-certification-api
- baseURL: https://partner-api.sensehq.com/v1
  baseurl_source: declared
  description: A company that is a client of your organization.
  name: Sense Talent Labs Company API
  phrasing_intents:
  - id: post_companies
    intent: Upsert company records
    question: How do I sync company records from my ATS into Sense?
  - id: get_companies
    intent: Get a company's details
    question: What are the details of a company in Sense?
  - id: patch_companies
    intent: Update a company record
    question: How do I update a company's address or phone number?
  - id: get_companies_possible_values
    intent: Get dropdown values for a company field
    question: What values are available for a company field like status?
  - id: put_companies_possible_values
    intent: Update dropdown values for a company field
    question: How do I sync the status options on companies with my ATS?
  phrasing_ops: 5
  slug: sense-talent-labs-company-api
- baseURL: https://partner-api.sensehq.com/v1
  baseurl_source: declared
  description: An internal person at your organization.
  name: Sense Talent Labs Internal User API
  phrasing_intents:
  - id: post_internal-users
    intent: Upsert internal users in bulk
    question: How do I sync my ATS internal users into Sense?
  - id: get_internal-users
    intent: Get an internal user's details
    question: What department and title does a particular internal user hold?
  - id: patch_internal-users
    intent: Update an internal user
    question: How do I deactivate an internal user?
  - id: get_internal-users_possible_values
    intent: List dropdown options for an internal user field
    question: What values can an internal user's department field take?
  - id: put_internal-users_possible_values
    intent: Update dropdown options for an internal user field
    question: How do I sync my ATS dropdown options with internal users?
  phrasing_ops: 5
  slug: sense-talent-labs-internaluser-api
- baseURL: https://partner-api.sensehq.com/v1
  baseurl_source: declared
  description: A job to be filled by a Candidate.
  name: Sense Talent Labs Job Order API
  phrasing_intents:
  - id: post_job-orders
    intent: Upsert job orders
    question: How do I push job orders from my ATS into Sense?
  - id: get_job-orders
    intent: Get a job order
    question: What are the details of one job order?
  - id: patch_job-orders
    intent: Update a job order
    question: How do I change the salary or title on a job order?
  - id: get_job-orders_possible_values
    intent: List possible values for a job order field
    question: What values can a job order field take, like shift or employment type?
  - id: put_job-orders_possible_values
    intent: Update possible values for a job order field
    question: How do I sync my ATS dropdown options with Sense?
  phrasing_ops: 5
  slug: sense-talent-labs-joborder-api
- baseURL: https://partner-api.sensehq.com/v1
  baseurl_source: declared
  description: A new prospective client or contact
  name: Sense Talent Labs Lead API
  phrasing_intents:
  - id: post_leads
    intent: Upsert a lead record
    question: How do I sync a new candidate from my ATS into Sense?
  - id: get_leads
    intent: Get a lead's details
    question: What company and status does a particular lead have?
  - id: patch_leads
    intent: Update a lead record
    question: How do I change a lead's status or company?
  - id: get_leads_possible_values
    intent: Get a lead field's dropdown options
    question: What values can a lead field accept, like status or source?
  - id: put_leads_possible_values
    intent: Update a lead field's dropdown options
    question: How do I sync the status options on leads with my ATS?
  phrasing_ops: 5
  slug: sense-talent-labs-lead-api
- baseURL: https://partner-api.sensehq.com/v1
  baseurl_source: declared
  description: A job that has been filled by a Candidate.
  name: Sense Talent Labs Placement API
  phrasing_intents:
  - id: post_placements
    intent: Upsert placement records
    question: How do I sync my job placements from the ATS into Sense?
  - id: get_placements
    intent: Get a placement
    question: What is the status of one placement?
  - id: patch_placements
    intent: Update a staffing placement
    question: How do I change the pay rate or hours on a placement?
  - id: get_placements_possible_values
    intent: Get dropdown options for a placement field
    question: What values can a placement field accept?
  - id: put_placements_possible_values
    intent: Update dropdown options for a placement field
    question: How do I sync my ATS dropdown options for placements?
  phrasing_ops: 5
  slug: sense-talent-labs-placement-api
- baseURL: https://partner-api.sensehq.com/v1
  baseurl_source: declared
  description: Sending a Candidate’s info for additional review.
  name: Sense Talent Labs Submission API
  phrasing_intents:
  - id: post_submissions
    intent: Upsert a submission
    question: How do I create or update a candidate submission in Sense?
  - id: get_submissions
    intent: Get a submission
    question: What status and details does a specific submission have?
  - id: patch_submissions
    intent: Update a submission
    question: How do I change a submission's status or pay rate?
  - id: get_submissions_possible_values
    intent: List possible values for a submission field
    question: What values can a submission field accept in the UI?
  - id: put_submissions_possible_values
    intent: Update possible values for a submission field
    question: How do I sync my ATS dropdown options with a submission field?
  phrasing_ops: 5
  slug: sense-talent-labs-submission-api
- baseURL: https://partner-api.sensehq.com/v1
  baseurl_source: declared
  description: A contact person at a Company.
  name: Sense Talent Labs Client Contact API
  phrasing_intents:
  - id: post_client-contacts
    intent: Upsert client contact records
    question: How do I upsert client contacts from my ATS into Sense?
  - id: get_client-contacts
    intent: Get a client contact record
    question: What are the details of one client contact record?
  - id: patch_client-contacts
    intent: Update a client contact record
    question: How do I update a client contact's email address?
  - id: get_client-contacts_possible_values
    intent: Get dropdown values for a client contact field
    question: What values are configured for a client contact field's dropdown?
  - id: put_client-contacts_possible_values
    intent: Update dropdown values for a client contact field
    question: How do I sync my ATS dropdown options with client contact fields?
  phrasing_ops: 5
  slug: sense-talent-labs-client-contact-api
artifact_total: 25
asyncapis:
- description: ''
  name: Sense Talent Labs Writeback Webhooks
  slug: sense-talent-labs-writeback-webhooks
common:
- group: other
  href: https://artifacts.apis.io/sense-talent-labs/capabilities/sense-talent-labs-capability-edges.yml
  title: Sense Talent Labs Business Capability Map
  type: CapabilityMap
  url: capabilities/sense-talent-labs-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/sense-talent-labs/overlays/sense-talent-labs-sense-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sense-talent-labs-sense-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.sensehq.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.sensehq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.sensehq.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.sensehq.com/
- group: company
  title: ''
  type: Blog
  url: https://www.sensehq.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.sensehq.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sensehq.com/sense-pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sensehq.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sensehq.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sensehq.com/
- group: auth
  title: ''
  type: Security
  url: https://www.sensehq.com/security
- group: auth
  href: https://artifacts.apis.io/sense-talent-labs/security/sense-talent-labs-trust-center.yml
  title: ''
  type: Compliance
  url: security/sense-talent-labs-trust-center.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.warden-ai.com/sense/candidate-matching
- group: auth
  href: https://artifacts.apis.io/sense-talent-labs/security/sense-talent-labs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sense-talent-labs-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/sense-talent-labs/lifecycle/sense-talent-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sense-talent-labs-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/sense-talent-labs/changelog/sense-talent-labs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sense-talent-labs-changelog.yml
- group: design
  href: https://artifacts.apis.io/sense-talent-labs/conventions/sense-talent-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sense-talent-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/sense-talent-labs/conventions/sense-talent-labs-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sense-talent-labs-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sense-talent-labs/authentication/sense-talent-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sense-talent-labs-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sense-talent-labs/scopes/sense-talent-labs-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sense-talent-labs-scopes.yml
- group: design
  href: https://artifacts.apis.io/sense-talent-labs/conformance/sense-talent-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sense-talent-labs-conformance.yml
- group: design
  href: https://artifacts.apis.io/sense-talent-labs/errors/sense-talent-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sense-talent-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sense-talent-labs/data-model/sense-talent-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sense-talent-labs-data-model.yml
- group: design
  href: https://artifacts.apis.io/sense-talent-labs/asyncapi/sense-talent-labs-writeback-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sense-talent-labs-writeback-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/sense-talent-labs/plans/sense-talent-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sense-talent-labs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sense-talent-labs/rate-limits/sense-talent-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sense-talent-labs-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/sense-talent-labs/packages/sense-talent-labs-packages.yml
  title: ''
  type: Packages
  url: packages/sense-talent-labs-packages.yml
- group: agent
  href: https://artifacts.apis.io/sense-talent-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/sense-talent-labs/llms/sense-talent-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sense-talent-labs-llms.txt
- group: auth
  href: https://artifacts.apis.io/sense-talent-labs/security/sense-talent-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sense-talent-labs-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/sense-talent-labs/terms/sense-talent-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sense-talent-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sense-talent-labs/privacy/sense-talent-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sense-talent-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sense-talent-labs/compliance/sense-talent-labs-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sense-talent-labs-compliance.yml
created: '2026-08-26'
description: Sense Talent Labs, operating as Sense (sensehq.com), is an AI-powered talent engagement and recruiting automation platform founded in 2016 and used by staffing firms and enterprise talent-acquisition teams. The product suite spans recruiting automation, a talent CRM, campaigns and journeys, candidate scoring and matching, an AI recruiter and chatbot, SMS/WhatsApp messaging, interview scheduling and referrals. Sense publishes a public partner-facing REST API — the Sense API — documented as an OpenAPI 3.0.2 definition at developer.sensehq.com, which synchronizes applicant-tracking-system data (candidates, job orders, placements, submissions, companies, client contacts, internal users, appointments, certifications and leads) into the Sense platform to drive workflow automation. A companion Write-back API specification defines the event payloads Sense pushes back out to a customer or ATS endpoint.
finops:
- has_sources: true
  method: derived
  name: Sense Talent Labs Finops
  primary_unit: subscription
  service_category: ''
  slug: sense-talent-labs-finops
  template: false
image: https://cdn.prod.website-files.com/613f2494a7d5cd1817022b81/6193a3272e0a012eb26f998c_Fav-256.png
layout: provider
modified: '2026-08-26'
name: Sense Talent Labs
nav: Providers
network: true
overview: 'Sense Talent Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Appointment API, Authentication API, Candidate API, and 8 more. Tagged areas include Human Resources, Recruiting, Talent Acquisition, Staffing, and Applicant Tracking.


  The Sense Talent Labs catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Sense Talent Labs'' developer surface includes documentation, API reference, engineering blog, support, pricing, changelog, authentication, and 28 more developer resources.'
plans:
- name: Sense Talent Labs Plans Pricing
  plan_count: 6
  slug: sense-talent-labs-plans-pricing
- name: Sense Talent Labs Price Estimates
  plan_count: 0
  slug: sense-talent-labs-price-estimates
random_paper: 18
rate_limits:
- limit_count: 3
  name: Sense Talent Labs Rate Limits
  slug: sense-talent-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Sense Talent Labs API Rules
  rule_count: 55
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 5
  slug: sense-talent-labs-rules
scopes:
- name: Sense Talent Labs Scopes
  scope_count: 1
  slug: sense-talent-labs-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: strong
  composite: 65.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 18.8
      score: 42.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 59.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.06
  coverage:
    artifact_dirs: 37
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 63.1
    developer_ergonomics: 45.9
    discoverability: 66.1
    operational_transparency: 73.8
  previous_composite: 65.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 42.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/sense-talent-labs/sense-talent-labs-2026-09-02T154856.png
security:
- kind: authentication
  name: Sense Talent Labs Authentication
  slug: sense-talent-labs-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Sense Talent Labs Domain Security
  slug: sense-talent-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sense Talent Labs Vulnerability Disclosure
  slug: sense-talent-labs-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Sense Talent Labs Trust Center
  slug: sense-talent-labs-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: sense-incremental-change-events
  slug: sense-talent-labs-incremental-change-events
  url: https://artifacts.apis.io/sense-talent-labs/skills/sense-talent-labs-incremental-change-events.md
- name: sense-initial-ats-sync
  slug: sense-talent-labs-initial-ats-sync
  url: https://artifacts.apis.io/sense-talent-labs/skills/sense-talent-labs-initial-ats-sync.md
- name: sense-receive-writebacks
  slug: sense-talent-labs-receive-writebacks
  url: https://artifacts.apis.io/sense-talent-labs/skills/sense-talent-labs-receive-writebacks.md
slug: sense-talent-labs
tags:
- Human Resources
- Recruiting
- Talent Acquisition
- Staffing
- Applicant Tracking
- Candidate Engagement
- Recruiting Automation
- Talent CRM
- Messaging
- Interview Scheduling
- Artificial Intelligence
- Software-as-a-Service
website: https://www.sensehq.com/
---
