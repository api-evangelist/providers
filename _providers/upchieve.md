---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 27.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 47
  human_in_the_loop: 2
  name: UPchieve Agentic Access
  operation_count: 117
  slug: upchieve-agentic-access
  summary_line: 117 operations · 47 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: A public, unauthenticated remote MCP server on the UPchieve help center that lets an agent search help articles, read one article as Markdown and list the help center collections. The help center adve
  name: UPchieve Help Center MCP Server
  slug: upchieve-help-center-mcp
- baseURL: https://virtserver.swaggerhub.com/upchieveorg/subway/1.0.0
  baseurl_source: declared
  description: Authentication and authorization actions to validate user
  name: UPchieve Authorization API
  slug: upchieve-authorization-api
- baseURL: https://virtserver.swaggerhub.com/upchieveorg/subway/1.0.0
  baseurl_source: declared
  description: Things to do with calendar and scheduling
  name: UPchieve Calendar API
  slug: upchieve-calendar-api
- baseURL: https://virtserver.swaggerhub.com/upchieveorg/subway/1.0.0
  baseurl_source: declared
  description: How to handle sending contact forms
  name: UPchieve Contact API
  slug: upchieve-contact-api
- baseURL: https://virtserver.swaggerhub.com/upchieveorg/subway/1.0.0
  baseurl_source: declared
  description: Edu admin actions
  name: UPchieve Education API
  slug: upchieve-education-api
- baseURL: https://virtserver.swaggerhub.com/upchieveorg/subway/1.0.0
  baseurl_source: declared
  description: Handling eligibility of schools, students and volunteers
  name: UPchieve Eligibility API
  slug: upchieve-eligibility-api
- baseURL: https://virtserver.swaggerhub.com/upchieveorg/subway/1.0.0
  baseurl_source: declared
  description: Actions on gathering session feedback
  name: UPchieve Feedback API
  slug: upchieve-feedback-api
- baseURL: https://virtserver.swaggerhub.com/upchieveorg/subway/1.0.0
  baseurl_source: declared
  description: In session message moderation
  name: UPchieve moderate message API
  slug: upchieve-moderate-message-api
- baseURL: https://virtserver.swaggerhub.com/upchieveorg/subway/1.0.0
  baseurl_source: declared
  description: Handling push notifications
  name: UPchieve Notification API
  slug: upchieve-notification-api
- baseURL: https://virtserver.swaggerhub.com/upchieveorg/subway/1.0.0
  baseurl_source: declared
  description: The progress-reports API from UPchieve, for progress-reports.
  name: UPchieve Progress Reports API
  slug: upchieve-progress-reports-api
- baseURL: https://virtserver.swaggerhub.com/upchieveorg/subway/1.0.0
  baseurl_source: declared
  description: Submitting and getting references
  name: UPchieve Reference API
  slug: upchieve-reference-api
- baseURL: https://virtserver.swaggerhub.com/upchieveorg/subway/1.0.0
  baseurl_source: declared
  description: Handling referral codes
  name: UPchieve Referral API
  slug: upchieve-referral-api
- baseURL: https://virtserver.swaggerhub.com/upchieveorg/subway/1.0.0
  baseurl_source: declared
  description: Actions on gathering and setting session feedback
  name: UPchieve Reports API
  slug: upchieve-reports-api
- baseURL: https://virtserver.swaggerhub.com/upchieveorg/subway/1.0.0
  baseurl_source: declared
  description: Session management
  name: UPchieve Session API
  slug: upchieve-session-api
- baseURL: https://virtserver.swaggerhub.com/upchieveorg/subway/1.0.0
  baseurl_source: declared
  description: Actions taken on or for a student user
  name: UPchieve Students API
  slug: upchieve-students-api
- baseURL: https://virtserver.swaggerhub.com/upchieveorg/subway/1.0.0
  baseurl_source: declared
  description: The subjects API from UPchieve, for subjects.
  name: UPchieve Subjects API
  slug: upchieve-subjects-api
- baseURL: https://virtserver.swaggerhub.com/upchieveorg/subway/1.0.0
  baseurl_source: declared
  description: Gathering and submitting surveys
  name: UPchieve Survey API
  slug: upchieve-survey-api
- baseURL: https://virtserver.swaggerhub.com/upchieveorg/subway/1.0.0
  baseurl_source: declared
  description: Actions for executing training
  name: UPchieve Training API
  slug: upchieve-training-api
- baseURL: https://virtserver.swaggerhub.com/upchieveorg/subway/1.0.0
  baseurl_source: declared
  description: Endpoints only used by Twilio API
  name: UPchieve Twilio API
  slug: upchieve-twilio-api
- baseURL: https://virtserver.swaggerhub.com/upchieveorg/subway/1.0.0
  baseurl_source: declared
  description: Actions taken on users
  name: UPchieve User API
  slug: upchieve-user-api
- baseURL: https://virtserver.swaggerhub.com/upchieveorg/subway/1.0.0
  baseurl_source: declared
  description: Infrastructure/Metadata
  name: UPchieve Utility API
  slug: upchieve-utility-api
- baseURL: https://virtserver.swaggerhub.com/upchieveorg/subway/1.0.0
  baseurl_source: declared
  description: Validates user actions
  name: UPchieve Verification API
  slug: upchieve-verification-api
- baseURL: https://virtserver.swaggerhub.com/upchieveorg/subway/1.0.0
  baseurl_source: declared
  description: Actions taken on volunteers
  name: UPchieve Volunteers API
  slug: upchieve-volunteers-api
artifact_total: 37
common:
- group: docs
  title: ''
  type: Documentation
  url: https://dev.upchieve.org/
- group: agent
  href: https://artifacts.apis.io/upchieve/agentic-access/upchieve-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/upchieve-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/upchieve/rate-limits/upchieve-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/upchieve-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/upchieve/plans/upchieve-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/upchieve-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/upchieve/rules/upchieve-rules.yml
  title: ''
  type: Spectral
  url: rules/upchieve-rules.yml
- group: design
  href: https://artifacts.apis.io/upchieve/json-ld/upchieve-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/upchieve-context.jsonld
- group: design
  href: https://artifacts.apis.io/upchieve/vocabulary/upchieve-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/upchieve-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/upchieve/data-model/upchieve-data-model.yml
  title: ''
  type: DataModel
  url: data-model/upchieve-data-model.yml
- group: design
  href: https://artifacts.apis.io/upchieve/conventions/upchieve-conventions.yml
  title: ''
  type: Conventions
  url: conventions/upchieve-conventions.yml
- group: design
  href: https://artifacts.apis.io/upchieve/errors/upchieve-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/upchieve-problem-types.yml
- group: design
  href: https://artifacts.apis.io/upchieve/conformance/upchieve-conformance.yml
  title: ''
  type: Conformance
  url: conformance/upchieve-conformance.yml
- group: agent
  href: https://artifacts.apis.io/upchieve/llms/upchieve-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upchieve-llms.txt
- group: build
  href: https://artifacts.apis.io/upchieve/mcp/upchieve-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/upchieve-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/upchieve/hosts/upchieve-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/upchieve-hosts.yml
- group: build
  href: https://artifacts.apis.io/upchieve/integrations/upchieve-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/upchieve-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/upchieve/vendors/upchieve-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/upchieve-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.upchieve.org/en/articles/77-getting-started-as-a-coach
- group: auth
  href: https://artifacts.apis.io/upchieve/authentication/upchieve-authentication.yml
  title: ''
  type: Authentication
  url: authentication/upchieve-authentication.yml
- group: auth
  href: https://artifacts.apis.io/upchieve/security/upchieve-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upchieve-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://upchieve.org
- group: operate
  title: ''
  type: Support
  url: https://help.upchieve.org/en
- group: company
  title: ''
  type: Blog
  url: https://upchieve.org/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/UPchieve
- group: start
  title: ''
  type: SignUp
  url: https://app.upchieve.org/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.upchieve.org/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://upchieve.org/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://upchieve.org/legal
- group: other
  title: ''
  type: Leadership
  url: https://upchieve.org/team
- group: company
  title: ''
  type: Newsroom
  url: https://upchieve.org/press
- group: operate
  title: ''
  type: Contact
  url: https://upchieve.org/contact
- group: operate
  title: ''
  type: FAQ
  url: https://upchieve.org/faqs
- group: build
  title: ''
  type: SourceCode
  url: https://gitlab.com/upchieve/subway
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://help.upchieve.org/en/articles/40-how-to-delete-your-account-or-data
created: '2026-12-24'
description: UPchieve, Inc. is a 501(c)(3) nonprofit that provides completely free, 24/7 online tutoring and college counseling to low-income US high school students, matched with trained volunteer coaches. Its web app is open source (UPchieve/server on GitHub, active development on GitLab subway) and ships an OpenAPI description of the backend that powers sessions, training, surveys and reports; its help center at help.upchieve.org publishes an llms.txt index and a public remote MCP server for searching and reading help articles.
image: http://static1.squarespace.com/static/57c0d8d1e58c622e8b6d5328/t/60be716a5297dc211eaf7a17/1623093610285/website.png?format=1500w
json_schemas:
- name: Healthcheck
  property_count: 1
  slug: upchieve-healthcheck
- name: IntegerBoolean
  property_count: 0
  slug: upchieve-integer-boolean
- name: ScheduleDay
  property_count: 24
  slug: upchieve-schedule-day
- name: SchoolId
  property_count: 0
  slug: upchieve-school-id
- name: SessionId
  property_count: 0
  slug: upchieve-session-id
- name: UserRegistrationPrototype
  property_count: 6
  slug: upchieve-user-registration-prototype
jsonld:
- class_count: 4
  name: Upchieve Context
  property_count: 7
  slug: upchieve-context
layout: provider
mcp_servers:
- description: Public remote MCP server on the UPchieve help center. It searches and reads help-center articles as Markdown. It does not expose the tutoring app backend.
  name: UPchieve Help Center MCP Server
  slug: upchieve-help-center-mcp-server
modified: '2026-12-24'
name: UPchieve
nav: Providers
network: true
overview: 'UPchieve publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Authorization API, Calendar API, Contact API, and 20 more. Tagged areas include Company, Education, Tutoring, Non-Profit, and EdTech.


  The UPchieve catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  UPchieve''s developer surface includes documentation, getting-started guide, authentication, support, engineering blog, signup flow, FAQ, and 26 more developer resources.'
plans:
- name: UPchieve Plans Pricing
  plan_count: 1
  slug: upchieve-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 1
  name: UPchieve Rate Limits
  slug: upchieve-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: UPchieve API Rules
  rule_count: 50
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 13
  slug: upchieve-rules
score:
  band: developing
  composite: 44.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 18.4
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.07
  coverage:
    artifact_dirs: 22
    catalog_earned: 66.8
    catalog_earned_first_party: 8.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 61.2
    developer_ergonomics: 39.5
    discoverability: 78.3
    operational_transparency: 9.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: UPchieve Authentication
  slug: upchieve-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: UPchieve Domain Security
  slug: upchieve-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: upchieve
tags:
- Company
- Education
- Tutoring
- Non-Profit
- EdTech
- Open Source
- Volunteering
website: https://upchieve.org
---
