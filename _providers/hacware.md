---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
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
    agent_skills: documented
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 53
  human_in_the_loop: 3
  name: Hacware Agentic Access
  operation_count: 113
  slug: hacware-agentic-access
  summary_line: 113 operations · 53 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.hacware.com
  baseurl_source: declared
  description: The Admin API from Hacware — 3 operation(s) for admin.
  name: Hacware Admin API
  phrasing_intents:
  - id: PostAPIAuth
    intent: Get API access tokens for a developer app
    question: How do I get access and refresh tokens for my developer application?
  - id: PostAPIStatus
    intent: Check the API health status
    question: Is the API currently up and responding?
  - id: PostTieredAPIAuth
    intent: Get API access tokens for a partner tier app
    question: How do I sign in to the partner tier API with my secret key?
  phrasing_ops: 3
  slug: hacware-admin-api
- baseURL: https://app.hacware.com
  baseurl_source: declared
  description: The Compliance API from Hacware — 7 operation(s) for compliance.
  name: Hacware Compliance API
  phrasing_intents:
  - id: Authentication_Information
    intent: Describe the evidence provider's auth type
    question: What kind of authentication does the evidence provider use?
  - id: ComplianceAuthentication
    intent: Log in and get an access token
    question: How do I authenticate to the compliance API and get an access token?
  - id: EvidenceData
    intent: Get one piece of evidence
    question: How do I read the details of a single piece of evidence?
  - id: EvidenceDataDownload
    intent: Download a piece of evidence as a document
    question: How do I download an evidence piece as a document?
  - id: Evidences
    intent: List the evidence the instance provides
    question: Which evidence does this compliance instance provide?
  - id: Settings
    intent: Get the compliance settings
    question: What settings are configured for compliance?
  - id: SettingsUpdate
    intent: Update the compliance settings
    question: How do I change the compliance settings?
  - id: TokenRefresh
    intent: Refresh the access token
    question: How do I refresh my access token with a refresh token?
  phrasing_ops: 8
  slug: hacware-compliance-api
- baseURL: https://app.hacware.com
  baseurl_source: declared
  description: The Compliance-Tenant API from Hacware — 5 operation(s) for compliance-tenant.
  name: Hacware Compliance-Tenant API
  phrasing_intents:
  - id: AuthenticationInformation
    intent: Get fields needed to authenticate
    question: What credentials does the compliance API need for authentication?
  - id: ComplianceRoot
    intent: Get public compliance information
    question: What public information does this compliance implementation expose?
  - id: EvidenceData
    intent: Retrieve evidence data
    question: How do I retrieve the evidence data for a compliance check?
  - id: Get_Settings
    intent: Download compliance settings
    question: Where can I download the compliance settings?
  - id: Evidences
    intent: List possible compliance evidences
    question: Which evidences can I collect for compliance checks?
  phrasing_ops: 5
  slug: hacware-compliance-tenant-api
- baseURL: https://app.hacware.com
  baseurl_source: declared
  description: The Customer API from Hacware — 6 operation(s) for customer.
  name: Hacware Customer API
  phrasing_intents:
  - id: GetCompanyDNS
    intent: Get company DNS information
    question: What DNS records does my company use for HacWare?
  - id: PostBrandUpload
    intent: Upload a company logo and name
    question: How do I upload my company logo and change the application name?
  - id: PostBrandUploadReporter
    intent: Upload a logo for the reporter app
    question: Can I upload a company logo for the reporter interface?
  - id: PostCustomDomain
    intent: Set a custom domain
    question: How do I change my tenant's default domain to my own custom domain?
  - id: PostUpdateCompanyInformation
    intent: Update company information
    question: How do I change the CEO, security officer and phishing report email?
  - id: ResetCustomDomain
    intent: Reset the custom domain
    question: How do I remove my custom domain and go back to the default?
  phrasing_ops: 6
  slug: hacware-customer-api
- baseURL: https://app.hacware.com
  baseurl_source: declared
  description: The Email-Tenant API from Hacware — 1 operation(s) for email-tenant.
  name: Hacware Email-Tenant API
  phrasing_intents:
  - id: EnableWelcomeEmail
    intent: Turn the welcome email on or off
    question: How do I stop new users getting a welcome email?
  phrasing_ops: 1
  slug: hacware-email-tenant-api
- baseURL: https://app.hacware.com
  baseurl_source: declared
  description: The Group API from Hacware — 12 operation(s) for group.
  name: Hacware Group API
  phrasing_intents:
  - id: DelMicrosoftSecurityGroups
    intent: Delete a synced Microsoft Security Group
    question: How do I unlink a Microsoft Security Group from HacWare licenses?
  - id: GetGroupList
    intent: List groups in the account
    question: Which groups exist in my HacWare account?
  - id: GetMicrosoftSecurityGroupMembers
    intent: List members of a synced MS group
    question: Who are the users synced to a Microsoft Security Group?
  - id: GetMicrosoftSecurityGroups
    intent: List Microsoft Security Groups
    question: What Microsoft Security Groups are connected to Outlook?
  - id: GetMicrosoftSecurityGroupsSyncList
    intent: Get the current synced MS group
    question: Which Microsoft Security Group is currently synced to my licenses?
  - id: PostAddGroup
    intent: Create a group
    question: How do I create a new group for my users?
  - id: PostAddGroupMember
    intent: Add a user to a group
    question: How do I put a user into a group?
  - id: PostDeleteGroup
    intent: Delete a group
    question: How do I delete a group I no longer use?
  phrasing_ops: 12
  slug: hacware-group-api
- baseURL: https://app.hacware.com
  baseurl_source: declared
  description: The Multi-Tenant API from Hacware — 5 operation(s) for multi-tenant.
  name: Hacware Multi-Tenant API
  phrasing_intents:
  - id: AddCustomer
    intent: Create a customer account and invite the admin
    question: How do I create a new customer account and invite the security officer to finish setup?
  - id: CustomerList
    intent: List customers under a partner
    question: Which customers does a partner have and how much do they use each month?
  - id: CancelCustomerSubscription
    intent: Cancel a customer's subscription
    question: How do I cancel a customer's subscription and remove them?
  - id: UpdateCustomerSubscription
    intent: Update a customer's subscription
    question: How do I change a customer's subscription product and billing cycle?
  - id: GetPartner
    intent: Get a partner's account and subscription status
    question: What is the subscription status of a partner account?
  - id: UpdatePartner
    intent: Update a partner's account and subscription
    question: How do I change a partner's contract type or disable their account?
  - id: PartnerList
    intent: List all partners under a tenant
    question: Which partner accounts exist under my tiered tenant account?
  - id: PostInvitePartner
    intent: Create a partner account and invite the admin
    question: How do I create a new partner account and invite the super admin?
  phrasing_ops: 8
  slug: hacware-multi-tenant-api
- baseURL: https://app.hacware.com
  baseurl_source: declared
  description: The Phishing API from Hacware — 17 operation(s) for phishing.
  name: Hacware Phishing API
  phrasing_intents:
  - id: DeleteRemoveCustomSimulation
    intent: Remove a custom phishing simulation
    question: How do I stop a custom phishing simulation from being sent in future campaigns?
  - id: GetCustomPhishSimulationsList
    intent: List custom phishing simulations
    question: Which custom phishing simulations are available for my organization?
  - id: GetPhishCampaign
    intent: List phishing campaigns
    question: What phishing campaigns have been run?
  - id: GetPhishResponses
    intent: List phishing simulation responses
    question: Who passed or failed each phishing simulation?
  - id: GetPhishResponsesReport
    intent: Get phishing responses with metrics
    question: What are the phishing campaign metrics along with the responses?
  - id: GetPhishSimulationTemplate
    intent: Get a phishing simulation template
    question: How do I retrieve a phishing simulation template by its name?
  - id: GetPhishSimulationsList
    intent: List phishing simulations
    question: What phishing and smishing simulations are available?
  - id: GetPhishUsers
    intent: Search phishing test users
    question: Which users have failed phishing tests?
  phrasing_ops: 17
  slug: hacware-phishing-api
- baseURL: https://app.hacware.com
  baseurl_source: declared
  description: The Report API from Hacware — 16 operation(s) for report.
  name: Hacware Report API
  phrasing_intents:
  - id: GetAverageDaysTraining
    intent: Average days to complete training
    question: How long does it take, on average, for users to finish security training?
  - id: GetCompanyReport
    intent: Get the company phishing risk report
    question: What is my company's overall risk of a phishing breach?
  - id: GetDarkBreachReport
    intent: List dark web breached accounts
    question: Which of our employees' accounts have been found on the dark web?
  - id: GetDarkWebBreachCount
    intent: Count dark web breaches per user
    question: How many dark web breaches are recorded for each user?
  - id: GetExportAllPhishingHistory
    intent: Export all phishing simulation failures
    question: Can I export every phishing simulation failure as a CSV?
  - id: GetFailedSimulationsCount
    intent: Count failed phishing simulations
    question: How many phishing simulations have failed across the company?
  - id: GetFailedSimulationsReport
    intent: Report failed phishing simulations by date range
    question: What does the failed phishing simulation report look like for the last week?
  - id: GetMultipleFailureCount
    intent: Count users with multiple phishing failures
    question: How many users have failed phishing simulations more than once?
  phrasing_ops: 16
  slug: hacware-report-api
- baseURL: https://app.hacware.com
  baseurl_source: declared
  description: The Training API from Hacware — 28 operation(s) for training.
  name: Hacware Training API
  phrasing_intents:
  - id: AddCourseMember
    intent: Enroll a user in a course
    question: How do I enroll a new employee in a security awareness course?
  - id: GetCourseList
    intent: List courses in the account
    question: What courses are available in my account?
  - id: GetCourseQuiz
    intent: Get a course or the courses a user is in
    question: Which course is a particular user enrolled in?
  - id: GetCourseQuizList
    intent: List course and quiz recommendations
    question: What course and quiz recommendations exist for a given topic?
  - id: GetCourseRecList
    intent: List course recommendations
    question: Which course recommendations are available for a given course type?
  - id: getApiV1TrainCourseListRec
    intent: List course recommendations and templates
    question: What course templates are available for a given course type?
  - id: GetLessonPlanList
    intent: List lesson plans
    question: What lesson plans exist in my account?
  - id: GetQuizRecList
    intent: List quiz recommendations
    question: What quiz recommendations exist for a given topic?
  phrasing_ops: 28
  slug: hacware-training-api
- baseURL: https://app.hacware.com
  baseurl_source: declared
  description: The User API from Hacware — 9 operation(s) for user.
  name: Hacware User API
  phrasing_intents:
  - id: GetUserDeptManagment
    intent: List departments a user can manage
    question: Which departments is a given user allowed to manage?
  - id: GetUserList
    intent: List all users
    question: Who are all the users in the security awareness system?
  - id: GetUserReports
    intent: Search users by filters
    question: How do I find users who failed their most recent phishing simulation?
  - id: GetUserSMSStatus
    intent: Check a user's SMS status for smishing
    question: Can I enroll a user in a smishing simulation?
  - id: GetUserVulnerability
    intent: Find users by vulnerability score
    question: Which users have the highest vulnerability scores?
  - id: GetUserWithEmail
    intent: Look up a user by email
    question: What information is stored for a specific user?
  - id: PostAddUsers
    intent: Add new users to the system
    question: How do I bulk add new users to the security awareness platform?
  - id: PostUserDeptManagment
    intent: Grant or remove department management
    question: How do I let a user manage a department?
  phrasing_ops: 9
  slug: hacware-user-api
artifact_total: 32
collections:
- collection_type: open
  name: Security Awareness API Documentation Admin API
  slug: open-hacware-admin-api
- collection_type: open
  name: Security Awareness API Documentation Admin Compliance API
  slug: open-hacware-compliance-api
- collection_type: open
  name: Security Awareness API Documentation Admin Compliance-Tenant API
  slug: open-hacware-compliance-tenant-api
- collection_type: open
  name: Security Awareness API Documentation Admin Customer API
  slug: open-hacware-customer-api
- collection_type: open
  name: Security Awareness API Documentation Admin Email-Tenant API
  slug: open-hacware-email-tenant-api
- collection_type: open
  name: Security Awareness API Documentation Admin Group API
  slug: open-hacware-group-api
- collection_type: open
  name: Security Awareness API Documentation Admin Multi-Tenant API
  slug: open-hacware-multi-tenant-api
- collection_type: open
  name: Security Awareness API Documentation Admin Phishing API
  slug: open-hacware-phishing-api
- collection_type: open
  name: Security Awareness API Documentation Admin Report API
  slug: open-hacware-report-api
- collection_type: open
  name: Security Awareness API Documentation Admin Training API
  slug: open-hacware-training-api
- collection_type: open
  name: Security Awareness API Documentation Admin User API
  slug: open-hacware-user-api
common:
- group: commercial
  href: https://artifacts.apis.io/hacware/plans/hacware-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hacware-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/hacware/capabilities/hacware-capability-edges.yml
  title: Hacware Business Capability Map
  type: CapabilityMap
  url: capabilities/hacware-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hacware/mcp/hacware-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/hacware-mcp.yml
- group: other
  href: https://artifacts.apis.io/hacware/overlays/hacware-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hacware-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://hacware.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hacware.com/dev.html
- group: docs
  title: ''
  type: Documentation
  url: https://www.hacware.com/doc/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://www.hacware.com/doc/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://hacware.com/dev.html#partner-app
- group: commercial
  title: ''
  type: Pricing
  url: https://hacware.com/dev.html
- group: start
  title: ''
  type: SignUp
  url: https://hacware.com/
- group: operate
  title: ''
  type: Support
  url: mailto:hello@hacware.com
- group: company
  title: ''
  type: Blog
  url: https://resources.hacware.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hacware.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hacware.com/privacy.pdf
- group: agent
  href: https://artifacts.apis.io/hacware/llms/hacware-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hacware-llms.txt
- group: agent
  href: https://artifacts.apis.io/hacware/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/hacware/security/hacware-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hacware-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/hacware/terms/hacware-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hacware-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hacware/privacy/hacware-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hacware-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hacware/eligibility/hacware-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hacware-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/hacware/data-license/hacware-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hacware-data-license.yml
created: '2026-07-17'
description: 'HacWare is an AI-powered security awareness training and phishing simulation platform that helps organizations reduce human-factor cyber risk. Its RESTful Security Awareness API lets partners and developers embed HacWare into their own products: schedule and manage AI-generated phishing simulations (clickable link, attachment, direct response, and SMS), enroll users in micro-training courses, lesson plans and quizzes, run dark web breach reporting and human-risk assessments, manage users, groups and Microsoft 365 security groups, and operate a multi-tenant partner/customer hierarchy with compliance evidence retrieval. The API is documented with apiDoc and exposes 114 operations across Phishing, Training, Reporting, User, Group, Compliance, and Multi-Tenant surfaces. HacWare is a Techstars portfolio company.'
finops:
- has_sources: true
  method: derived
  name: Hacware Finops
  primary_unit: credits
  service_category: ''
  slug: hacware-finops
  template: false
image: https://hacware.com/img/logo.png
layout: provider
modified: '2026-07-19'
name: Hacware
nav: Providers
network: true
overview: 'Hacware publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Admin API, Compliance API, Compliance-Tenant API, and 8 more. Tagged areas include Company, Security, Cybersecurity, Security Awareness, and Phishing.


  The Hacware catalog on APIs.io includes 1 Spectral governance ruleset.


  Hacware''s developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, support, engineering blog, and 15 more developer resources.'
plans:
- name: Hacware Plans Pricing
  plan_count: 3
  slug: hacware-plans-pricing
- name: Hacware Price Estimates
  plan_count: 0
  slug: hacware-price-estimates
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Hacware API Rules
  rule_count: 57
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 8
  slug: hacware-rules
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 50.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.94
  coverage:
    artifact_dirs: 34
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 54.7
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 51.9
  provenance:
    agentic_access: derived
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/hacware/hacware-2026-07-25T220524.png
security:
- kind: authentication
  name: Hacware Authentication
  slug: hacware-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Hacware Domain Security
  slug: hacware-domain-security
  summary_line: TLSv1.2 · DNSSEC · DMARC
skill_count: 3
skills:
- name: Enroll a user in security training
  slug: hacware-enroll-user-training
  url: https://artifacts.apis.io/hacware/skills/hacware-enroll-user-training.md
- name: Onboard a partner and create a customer (multi-tenant)
  slug: hacware-onboard-partner-customer
  url: https://artifacts.apis.io/hacware/skills/hacware-onboard-partner-customer.md
- name: Run an AI phishing simulation campaign
  slug: hacware-run-phishing-simulation
  url: https://artifacts.apis.io/hacware/skills/hacware-run-phishing-simulation.md
slug: hacware
tags:
- Company
- Security
- Cybersecurity
- Security Awareness
- Phishing
- Training
- Compliance
- Email Security
- Artificial Intelligence
website: https://hacware.com/
---
