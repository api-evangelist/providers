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
    openapi_examples: partial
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
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 1
  name: Spark Hire Agentic Access
  operation_count: 44
  slug: spark-hire-agentic-access
  summary_line: 44 operations · 25 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.sparkhire.com/v1.0
  baseurl_source: declared
  description: Authenticated user, plan, and company context.
  name: Spark Hire Account API
  phrasing_intents:
  - id: getMe
    intent: Get the user behind the API key
    question: Which user does this API key belong to?
  - id: getPlan
    intent: Get the company plan and limits
    question: What Spark Hire plan is my company on?
  - id: getCompany
    intent: Get a company's details
    question: How do I look up a company by UUID?
  phrasing_ops: 3
  slug: spark-hire-account-api
- baseURL: https://api.sparkhire.com/v1.0
  baseurl_source: declared
  description: Questions within an interview and reusable question sets.
  name: Spark Hire Interview Questions API
  phrasing_intents:
  - id: listInterviewQuestions
    intent: List the questions in an interview
    question: What questions are included in a scheduled interview?
  - id: createInterviewQuestion
    intent: Add a question to an interview
    question: How do I add a new question to an interview?
  - id: getInterviewQuestion
    intent: Get one question from an interview
    question: What is the text and type of a specific interview question?
  - id: updateInterviewQuestion
    intent: Update an interview question
    question: How do I change the wording of a question already in an interview?
  - id: deleteInterviewQuestion
    intent: Remove a question from an interview
    question: How do I remove a question from an interview?
  - id: listQuestionSets
    intent: List interview question sets
    question: What question sets are available for interviews?
  - id: createQuestionSet
    intent: Create a question set
    question: How do I create a reusable set of interview questions?
  - id: getQuestionSet
    intent: Get a question set
    question: What questions are in a particular question set?
  phrasing_ops: 10
  slug: spark-hire-interview-questions-api
- baseURL: https://api.sparkhire.com/v1.0
  baseurl_source: declared
  description: One-way and live video interviews.
  name: Spark Hire Interviews API
  phrasing_intents:
  - id: listInterviews
    intent: List interviews
    question: Which interviews are scheduled for a candidate?
  - id: createInterview
    intent: Create an interview for a candidate
    question: How do I schedule a one-way interview for a candidate?
  - id: getInterview
    intent: Get an interview
    question: What are the details of one interview?
  - id: updateInterview
    intent: Update an interview
    question: Can I change the candidate on an interview?
  - id: deleteInterview
    intent: Delete an interview
    question: How do I remove an interview?
  phrasing_ops: 5
  slug: spark-hire-interviews-api
- baseURL: https://api.sparkhire.com/v1.0
  baseurl_source: declared
  description: Jobs (requisitions) that interviews are organized under.
  name: Spark Hire Jobs API
  phrasing_intents:
  - id: listJobs
    intent: List hiring jobs
    question: Which jobs are open for hiring?
  - id: createJob
    intent: Create a hiring job
    question: How do I add a new job to the hiring system?
  - id: getJob
    intent: Get a hiring job
    question: What are the details of one job?
  - id: updateJob
    intent: Update a hiring job
    question: How do I rename an existing job?
  - id: deleteJob
    intent: Delete a hiring job
    question: How do I remove a job from the hiring system?
  phrasing_ops: 5
  slug: spark-hire-jobs-api
- baseURL: https://api.sparkhire.com/v1.0
  baseurl_source: declared
  description: Basic and advanced share links for reviewing interviews.
  name: Spark Hire Share Links API
  phrasing_intents:
  - id: getBasicShareLink
    intent: Get the basic share link for an interview
    question: How do I get the basic share link for an interview?
  - id: createBasicShareLink
    intent: Create a basic share link for an interview
    question: How do I generate a basic share link for an interview?
  - id: updateBasicShareLink
    intent: Update a basic share link
    question: Can I change the expiry date of a basic share link?
  - id: listShareLinks
    intent: List advanced share links
    question: Which advanced share links exist for my interviews?
  - id: createShareLink
    intent: Create an advanced share link
    question: How do I create an advanced share link for an interview?
  - id: getShareLink
    intent: Get an advanced share link
    question: How do I retrieve an advanced share link?
  - id: updateShareLink
    intent: Update an advanced share link
    question: Can I change the expiry date of an advanced share link?
  - id: deleteShareLink
    intent: Delete an advanced share link
    question: How do I delete an advanced share link?
  phrasing_ops: 8
  slug: spark-hire-share-links-api
- baseURL: https://api.sparkhire.com/v1.0
  baseurl_source: declared
  description: Company users (evaluators) and their integration API keys.
  name: Spark Hire Users API
  phrasing_intents:
  - id: listUsers
    intent: List users in the account
    question: Which users have access to my Spark Hire account?
  - id: createUser
    intent: Add a new user to the account
    question: How do I add a new team member to Spark Hire?
  - id: getUser
    intent: Get a user
    question: What role and email does a particular user have?
  - id: updateUser
    intent: Update a user's details
    question: Can I change an existing user's email or permission level?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove a former employee from the account?
  - id: getIntegrationKey
    intent: Get a user's integration API key
    question: Where do I find the API key for a user's integrations?
  - id: createIntegrationKey
    intent: Create a user's integration API key
    question: How do I generate a fresh integration API key for a user?
  - id: updateIntegrationKey
    intent: Rotate a user's integration API key
    question: How do I rotate a user's integration key?
  phrasing_ops: 9
  slug: spark-hire-users-api
- baseURL: https://api.sparkhire.com/v1.0
  baseurl_source: declared
  description: Event subscriptions for interview and job lifecycle changes.
  name: Spark Hire Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhooks
    question: Which webhooks are registered on my Spark Hire account?
  - id: createWebhook
    intent: Register a webhook URL for events
    question: How do I get interview events pushed to my own endpoint?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events?
  - id: replayWebhook
    intent: Redeliver a webhook event
    question: How do I resend the latest InterviewCompleted event to my endpoint?
  phrasing_ops: 4
  slug: spark-hire-webhooks-api
artifact_total: 22
collections:
- collection_type: open
  name: Spark Hire Account API
  slug: open-spark-hire-account-api
- collection_type: open
  name: Spark Hire Account Interview Questions API
  slug: open-spark-hire-interview-questions-api
- collection_type: open
  name: Spark Hire Account Interviews API
  slug: open-spark-hire-interviews-api
- collection_type: open
  name: Spark Hire Account Jobs API
  slug: open-spark-hire-jobs-api
- collection_type: open
  name: Spark Hire Account Share Links API
  slug: open-spark-hire-share-links-api
- collection_type: open
  name: Spark Hire Account Users API
  slug: open-spark-hire-users-api
- collection_type: open
  name: Spark Hire Account Webhooks API
  slug: open-spark-hire-webhooks-api
- collection_type: open
  name: Spark Hire API
  slug: open-spark-hire
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.sparkhire.com/feed/
- group: other
  href: https://artifacts.apis.io/spark-hire/capabilities/spark-hire-capability-edges.yml
  title: Spark Hire Business Capability Map
  type: CapabilityMap
  url: capabilities/spark-hire-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/spark-hire/agentic-access/spark-hire-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spark-hire-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spark-hire/security/spark-hire-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spark-hire-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spark-hire/authentication/spark-hire-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spark-hire-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spark-hire
- group: company
  title: ''
  type: Website
  url: https://www.sparkhire.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sparkhire.com/
- group: commercial
  href: https://artifacts.apis.io/spark-hire/plans/spark-hire-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spark-hire-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spark-hire/rate-limits/spark-hire-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spark-hire-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spark-hire/finops/spark-hire-finops.yml
  title: ''
  type: FinOps
  url: finops/spark-hire-finops.yml
created: '2026-07-10'
description: Spark Hire is a video interviewing and talent assessment platform that lets recruiters screen, interview, and evaluate candidates asynchronously and live. The Spark Hire REST API embeds video interviewing into an applicant tracking system or custom hiring app - programmatically managing jobs, one-way and live interviews, interview questions and question sets, company users (evaluators), candidate share links, and webhook subscriptions for interview and job lifecycle events. Responses are JSON over HTTPS under https://api.sparkhire.com/v1.0, authenticated with a per-user API key via HTTP Basic. API access is not self-serve - it must be enabled on your account by Spark Hire - but the API reference is fully public.
finops:
- has_sources: true
  method: generated
  name: Spark Hire Finops
  primary_unit: ''
  service_category: Human Resources and Recruiting Software
  slug: spark-hire-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spark-hire.png
layout: provider
modified: '2026-10-06'
name: Spark Hire
nav: Providers
network: true
overview: 'Spark Hire publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Interview Questions API, Interviews API, and 4 more. Tagged areas include Video Interviewing, Recruiting, Hiring, Human Resources, and Talent Assessment.


  The Spark Hire catalog on APIs.io includes 1 Spectral governance ruleset.


  Spark Hire''s developer surface includes authentication, documentation, and 9 more developer resources.'
plans:
- name: Spark Hire Plans Pricing
  plan_count: 4
  slug: spark-hire-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 2
  name: Spark Hire Rate Limits
  slug: spark-hire-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Spark Hire API Rules
  rule_count: 50
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 2
  slug: spark-hire-rules
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.16
      facet: regulatory
      mean: 18.8
      score: 11.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.08
  coverage:
    artifact_dirs: 18
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 54.1
    developer_ergonomics: 12.8
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 25.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spark-hire/spark-hire-2026-09-02T160328.png
security:
- kind: authentication
  name: Spark Hire Authentication
  slug: spark-hire-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Spark Hire Domain Security
  slug: spark-hire-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: spark-hire
tags:
- Video Interviewing
- Recruiting
- Hiring
- Human Resources
- Talent Assessment
- Applicant Tracking
website: https://www.sparkhire.com
---
