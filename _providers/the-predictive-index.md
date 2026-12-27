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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://integrations.predictiveindex.com
  baseurl_source: declared
  description: The Behavioral Assessments API from The Predictive Index — 1 operation(s) for behavioral assessments.
  name: The Predictive Index Behavioral Assessments API
  phrasing_intents:
  - id: getBehavioralAssessmentReport
    intent: Generate a Behavioral Assessment PDF report
    question: Can I get a PDF report of a candidate's Behavioral Assessment?
  phrasing_ops: 1
  slug: the-predictive-index-behavioral-assessments-api
- baseURL: https://integrations.predictiveindex.com
  baseurl_source: declared
  description: The Candidates API from The Predictive Index — 3 operation(s) for candidates.
  name: The Predictive Index Candidates API
  phrasing_intents:
  - id: listCandidates
    intent: Search for an existing candidate
    question: How do I find a candidate already in the system?
  - id: createCandidate
    intent: Create a candidate and send an assessment
    question: How do I add a new candidate and send them an assessment in one step?
  - id: updateCandidate
    intent: Assign an existing candidate to a different job
    question: How do I move an existing candidate to a different job?
  - id: getCandidateInsightsPacket
    intent: Generate a Candidate Insights package
    question: How do I generate a Candidate Insights package for a candidate?
  phrasing_ops: 4
  slug: the-predictive-index-candidates-api
- baseURL: https://integrations.predictiveindex.com
  baseurl_source: declared
  description: The Employees API from The Predictive Index — 2 operation(s) for employees.
  name: The Predictive Index Employees API
  phrasing_intents:
  - id: listEmployees
    intent: Find an existing employee
    question: Can I look up an employee who already exists in the Predictive Index system?
  - id: getEmployeeCoachingGuide
    intent: Generate an employee coaching guide PDF
    question: How do I generate a coaching guide PDF for one employee?
  phrasing_ops: 2
  slug: the-predictive-index-employees-api
- baseURL: https://integrations.predictiveindex.com
  baseurl_source: declared
  description: The Jobs API from The Predictive Index — 1 operation(s) for jobs.
  name: The Predictive Index Jobs API
  phrasing_intents:
  - id: listJobs
    intent: List organizational jobs
    question: Which positions are in my organization?
  phrasing_ops: 1
  slug: the-predictive-index-jobs-api
artifact_total: 17
asyncapis:
- description: ''
  name: The Predictive Index Webhooks
  slug: the-predictive-index-webhooks
collections:
- collection_type: open
  name: The Predictive Index Integration Behavioral Assessments API
  slug: open-the-predictive-index-behavioral-assessments-api
- collection_type: open
  name: The Predictive Index Integration Behavioral Assessments Candidates API
  slug: open-the-predictive-index-candidates-api
- collection_type: open
  name: The Predictive Index Integration Behavioral Assessments Employees API
  slug: open-the-predictive-index-employees-api
- collection_type: open
  name: The Predictive Index Integration Behavioral Assessments Jobs API
  slug: open-the-predictive-index-jobs-api
common:
- group: commercial
  href: https://artifacts.apis.io/the-predictive-index/plans/the-predictive-index-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/the-predictive-index-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.predictiveindex.com/blog/feed/
- group: other
  href: https://artifacts.apis.io/the-predictive-index/capabilities/the-predictive-index-capability-edges.yml
  title: The Predictive Index Business Capability Map
  type: CapabilityMap
  url: capabilities/the-predictive-index-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.predictiveindex.com/
- group: agent
  href: https://artifacts.apis.io/the-predictive-index/mcp/the-predictive-index-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/the-predictive-index-mcp.yml
- group: auth
  href: https://artifacts.apis.io/the-predictive-index/security/the-predictive-index-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-predictive-index-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.predictiveindex.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.predictiveindex.com/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developers.predictiveindex.com/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.predictiveindex.com/getting-started
- group: auth
  href: https://artifacts.apis.io/the-predictive-index/authentication/the-predictive-index-authentication.yml
  title: ''
  type: Authentication
  url: authentication/the-predictive-index-authentication.yml
- group: design
  href: https://artifacts.apis.io/the-predictive-index/conventions/the-predictive-index-conventions.yml
  title: ''
  type: Conventions
  url: conventions/the-predictive-index-conventions.yml
- group: design
  href: https://artifacts.apis.io/the-predictive-index/asyncapi/the-predictive-index-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/the-predictive-index-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/the-predictive-index/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.predictiveindex.com
- group: auth
  title: ''
  type: Security
  url: https://www.predictiveindex.com/security/responsible-disclosure/
- group: auth
  href: https://artifacts.apis.io/the-predictive-index/security/the-predictive-index-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/the-predictive-index-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/the-predictive-index/well-known/the-predictive-index-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/the-predictive-index-security.txt
- group: agent
  href: https://artifacts.apis.io/the-predictive-index/well-known/the-predictive-index-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/the-predictive-index-well-known.yml
- group: agent
  href: https://artifacts.apis.io/the-predictive-index/llms/the-predictive-index-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-predictive-index-llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/predictiveindex
- group: company
  title: ''
  type: Blog
  url: https://www.predictiveindex.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.predictiveindex.com/company/contact-us/#support-case
- group: commercial
  title: ''
  type: Pricing
  url: https://www.predictiveindex.com/plans/
- group: start
  title: ''
  type: SignUp
  url: https://app.predictiveindex.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.predictiveindex.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.predictiveindex.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/the-predictive-index/terms/the-predictive-index-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/the-predictive-index-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/the-predictive-index/privacy/the-predictive-index-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/the-predictive-index-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/the-predictive-index/eligibility/the-predictive-index-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/the-predictive-index-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/the-predictive-index/data-license/the-predictive-index-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/the-predictive-index-data-license.yml
created: '2026-07-17'
description: The Predictive Index (PI) is a talent optimization platform that pairs 70+ years of behavioral science with software to help organizations hire, engage, and develop teams — behavioral and cognitive assessments, hiring and candidate screening, leadership development, employee engagement, and performance management. PI publishes a RESTful Integration API (on Azure API Management) that lets external systems such as ATS/HRIS platforms programmatically create candidates, send behavioral and cognitive assessments, retrieve jobs and results, and generate insight and coaching-guide reports — the same data that appears in the PI Portal software. Status-change notification webhooks push assessment completion events to listening systems. Backed by a $50M investment from General Catalyst.
finops:
- has_sources: true
  method: derived
  name: The Predictive Index Finops
  primary_unit: annual subscription priced by headcount
  service_category: ''
  slug: the-predictive-index-finops
  template: false
image: https://media.predictiveindex.com/wp-content/uploads/2025/02/25165442/ThePredictiveIndex_Thumbnail-1.jpg
layout: provider
modified: '2026-10-06'
name: The Predictive Index
nav: Providers
network: true
overview: 'The Predictive Index publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Behavioral Assessments API, Candidates API, Employees API, and 1 more. Tagged areas include Company, Talent Optimization, Human Resources, Assessment, and Behavioral Science.


  The The Predictive Index catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  The Predictive Index''s developer surface includes documentation, API reference, getting-started guide, authentication, engineering blog, support, pricing, and 24 more developer resources.'
plans:
- name: The Predictive Index Plans Pricing
  plan_count: 1
  slug: the-predictive-index-plans-pricing
- name: The Predictive Index Price Estimates
  plan_count: 0
  slug: the-predictive-index-price-estimates
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: The Predictive Index API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: the-predictive-index-rules
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 18.8
      score: 26.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.22
  coverage:
    artifact_dirs: 33
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 13.6
    contract_quality: 57.4
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 52.2
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/the-predictive-index/the-predictive-index-2026-08-17T082339.png
security:
- kind: authentication
  name: The Predictive Index Authentication
  slug: the-predictive-index-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: The Predictive Index Domain Security
  slug: the-predictive-index-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: The Predictive Index Vulnerability Disclosure
  slug: the-predictive-index-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: Send a PI assessment to a candidate
  slug: the-predictive-index-send-assessment
  url: https://artifacts.apis.io/the-predictive-index/skills/the-predictive-index-send-assessment.md
slug: the-predictive-index
tags:
- Company
- Talent Optimization
- Human Resources
- Assessment
- Behavioral Science
- Hiring
- Recruiting
- Employee Engagement
website: https://www.predictiveindex.com/
---
