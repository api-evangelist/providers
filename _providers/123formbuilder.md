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
  band: agent-ready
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: 123FormBuilder Agentic Access
  operation_count: 26
  slug: 123formbuilder-agentic-access
  summary_line: 26 operations · 17 acting
api_count: 1
apis:
- baseURL: https://api.123formbuilder.com/v2
  baseurl_source: declared
  description: Create and update billable accounts.
  name: 123FormBuilder Accounts API
  phrasing_intents:
  - id: accounts-create-new-account
    intent: Create a standalone user account
    question: How do I create a new standalone user account?
  - id: accounts-update-account
    intent: Update an account I created
    question: Can I change the plan of an account I created?
  phrasing_ops: 2
  slug: 123formbuilder-accounts-api
- baseURL: https://api.123formbuilder.com/v2
  baseurl_source: declared
  description: Create, list, read, update, and delete forms, fields, and submissions.
  name: 123FormBuilder Forms API
  phrasing_intents:
  - id: forms-list-forms
    intent: List forms
    question: Which forms do I have in 123FormBuilder?
  - id: forms-create-a-new-form
    intent: Create a form
    question: How do I create a new form?
  - id: forms-delete-multiple-forms
    intent: Delete several forms at once
    question: Can I delete multiple forms in one request?
  - id: forms-get-form-details
    intent: Get a form's details
    question: What are the settings of a particular form?
  - id: forms-update-form-details
    intent: Update a form's settings
    question: How do I rename a form or move it to a group?
  - id: forms-delete-a-form
    intent: Delete a form
    question: How do I delete a single form?
  - id: forms-get-form-fields
    intent: List a form's fields
    question: What fields does a given form have?
  - id: forms-get-submissions
    intent: List a form's submissions
    question: Which submissions have come in through a form?
  phrasing_ops: 11
  slug: 123formbuilder-forms-api
- baseURL: https://api.123formbuilder.com/v2
  baseurl_source: declared
  description: Organize forms into groups and share groups with subusers.
  name: 123FormBuilder Groups API
  phrasing_intents:
  - id: groups-get-all-user-groups
    intent: List all user groups
    question: Which user groups exist in my account?
  - id: groups-create-a-new-group
    intent: Create a user group
    question: How do I create a new group to organize my forms?
  - id: groups-get-group-details
    intent: Get a user group's details
    question: What are the details of a specific user group?
  - id: groups-update-group-data
    intent: Update a user group
    question: How do I rename an existing user group?
  - id: groups-get-all-forms-in-a-group
    intent: List forms in a group
    question: Which forms are in a particular user group?
  - id: groups-share-a-group-with-a-user
    intent: Share a group with a user
    question: How do I share a group with a colleague?
  - id: groups-unshare-a-group-from-a-user
    intent: Unshare a group from a user
    question: How do I stop sharing a user group with another user?
  phrasing_ops: 7
  slug: 123formbuilder-groups-api
- baseURL: https://api.123formbuilder.com/v2
  baseurl_source: declared
  description: JWT issuance, refresh, and invalidation.
  name: 123FormBuilder Login API
  phrasing_intents:
  - id: login-user-login
    intent: Log in a user with username or email
    question: How do I get a JWT to authenticate against the 123FormBuilder API?
  - id: login-refresh-token
    intent: Refresh an expired JWT
    question: How do I get a new JWT when my current one expires?
  - id: login-invalidate-token
    intent: Invalidate a JWT
    question: How do I revoke a JWT so it can't be used anymore?
  phrasing_ops: 3
  slug: 123formbuilder-login-api
- baseURL: https://api.123formbuilder.com/v2
  baseurl_source: declared
  description: Manage subusers, their permissions, and master account info.
  name: 123FormBuilder Users API
  phrasing_intents:
  - id: users-get-info-about-master-user-and-subusers
    intent: List master and subusers
    question: What subusers exist under my master account?
  - id: users-create-a-new-subuser
    intent: Create a subuser
    question: How do I add a new subuser with its own password?
  - id: users-update-user
    intent: Update a subuser
    question: How do I change a subuser's password?
  phrasing_ops: 3
  slug: 123formbuilder-users-api
arazzos:
- description: Obtain a JWT token and list the forms available to the authenticated user.
  name: 123FormBuilder Authenticate and List Forms
  slug: 123formbuilder-authenticate-and-list-forms-workflow
- description: Authenticate, list groups, read a chosen group's details, and list the forms it contains.
  name: 123FormBuilder Browse a Group's Forms
  slug: 123formbuilder-browse-group-forms-workflow
- description: Authenticate, create a group, create a form within it, then list the group's forms.
  name: 123FormBuilder Create a Form Inside a New Group
  slug: 123formbuilder-create-form-in-group-workflow
- description: Authenticate, read a form's details, enumerate its fields, and pull its submissions.
  name: 123FormBuilder Inspect a Form End to End
  slug: 123formbuilder-inspect-form-workflow
- description: Read a single submission, then update its approval and payment status.
  name: 123FormBuilder Moderate a Submission
  slug: 123formbuilder-moderate-submission-workflow
- description: List a form's submissions and, when any exist, fetch the full detail of the first one.
  name: 123FormBuilder Review a Form Submission
  slug: 123formbuilder-review-submission-workflow
artifact_total: 95
collections:
- collection_type: postman
  name: 123FormBuilder REST API v2
  slug: postman-123formbuilder-rest-api-v2
- collection_type: open
  name: 123FormBuilder REST API v2 Accounts API
  slug: open-123formbuilder-accounts-api
- collection_type: open
  name: 123FormBuilder REST API v2 Accounts Forms API
  slug: open-123formbuilder-forms-api
- collection_type: open
  name: 123FormBuilder REST API v2 Accounts Groups API
  slug: open-123formbuilder-groups-api
- collection_type: open
  name: 123FormBuilder REST API v2 Accounts Login API
  slug: open-123formbuilder-login-api
- collection_type: open
  name: 123FormBuilder REST API v2
  slug: open-123formbuilder-rest-api-v2
- collection_type: open
  name: 123FormBuilder REST API v2 Accounts Users API
  slug: open-123formbuilder-users-api
common:
- group: operate
  href: https://artifacts.apis.io/123formbuilder/rate-limits/123formbuilder-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/123formbuilder-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/123formbuilder/finops/123formbuilder-finops.yml
  title: ''
  type: FinOps
  url: finops/123formbuilder-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/123FormBuilder/123contacform-api-v1-php/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/123FormBuilder/123contacform-api-v1-php/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/123formbuilder/agentic-access/123formbuilder-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/123formbuilder-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/123formbuilder/security/123formbuilder-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/123formbuilder-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/123formbuilder/security/123formbuilder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/123formbuilder-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/123formbuilder/authentication/123formbuilder-authentication.yml
  title: ''
  type: Authentication
  url: authentication/123formbuilder-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/123formbuilder/overview
- group: design
  href: https://artifacts.apis.io/123formbuilder/arazzo/123formbuilder-authenticate-and-list-forms-workflow.yml
  title: 123FormBuilder Authenticate and List Forms
  type: Arazzo
  url: arazzo/123formbuilder-authenticate-and-list-forms-workflow.yml
- group: design
  href: https://artifacts.apis.io/123formbuilder/arazzo/123formbuilder-browse-group-forms-workflow.yml
  title: 123FormBuilder Browse a Group's Forms
  type: Arazzo
  url: arazzo/123formbuilder-browse-group-forms-workflow.yml
- group: design
  href: https://artifacts.apis.io/123formbuilder/arazzo/123formbuilder-create-form-in-group-workflow.yml
  title: 123FormBuilder Create a Form Inside a New Group
  type: Arazzo
  url: arazzo/123formbuilder-create-form-in-group-workflow.yml
- group: design
  href: https://artifacts.apis.io/123formbuilder/arazzo/123formbuilder-inspect-form-workflow.yml
  title: 123FormBuilder Inspect a Form End to End
  type: Arazzo
  url: arazzo/123formbuilder-inspect-form-workflow.yml
- group: design
  href: https://artifacts.apis.io/123formbuilder/arazzo/123formbuilder-moderate-submission-workflow.yml
  title: 123FormBuilder Moderate a Submission
  type: Arazzo
  url: arazzo/123formbuilder-moderate-submission-workflow.yml
- group: design
  href: https://artifacts.apis.io/123formbuilder/arazzo/123formbuilder-review-submission-workflow.yml
  title: 123FormBuilder Review a Form Submission
  type: Arazzo
  url: arazzo/123formbuilder-review-submission-workflow.yml
- group: company
  title: ''
  type: Website
  url: https://www.123formbuilder.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/123formbuilder
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/123FormBuilder/123contacform-api-v1-php
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/123FormBuilder/wix-code
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/123formbuilder
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.123formbuilder.com/developer/
- group: docs
  title: ''
  type: Documentation
  url: https://www.123formbuilder.com/developer/api-v2/
- group: other
  title: ''
  type: KnowledgeCenter
  url: https://www.123formbuilder.com/docs/all-categories/developers/
- group: start
  title: ''
  type: Signup
  url: https://www.123formbuilder.com/sign-up/
- group: start
  title: ''
  type: Login
  url: https://www.123formbuilder.com/login/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.123formbuilder.com/pricing/
- group: commercial
  href: https://artifacts.apis.io/123formbuilder/plans/123formbuilder-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/123formbuilder-plans-pricing.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.123formbuilder.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.123formbuilder.com/privacy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.123formbuilder.com/gdpr-compliance/
- group: company
  title: ''
  type: Blog
  url: https://www.123formbuilder.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.123formbuilder.com/contact-us/
- group: build
  title: ''
  type: Integrations
  url: https://www.123formbuilder.com/integrations/
- group: design
  href: https://artifacts.apis.io/123formbuilder/json-ld/123formbuilder-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/123formbuilder-context.jsonld
- group: design
  href: https://artifacts.apis.io/123formbuilder/rules/123formbuilder-rules.yml
  title: ''
  type: SpectralRules
  url: rules/123formbuilder-rules.yml
- group: design
  href: https://artifacts.apis.io/123formbuilder/vocabulary/123formbuilder-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/123formbuilder-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/123formbuilder/terms/123formbuilder-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/123formbuilder-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/123formbuilder/privacy/123formbuilder-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/123formbuilder-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/123formbuilder/compliance/123formbuilder-compliance.yml
  title: ''
  type: Attestations
  url: compliance/123formbuilder-compliance.yml
- group: other
  href: https://artifacts.apis.io/123formbuilder/eligibility/123formbuilder-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/123formbuilder-eligibility.yml
created: '2026-05-11'
description: 123FormBuilder is an online form, survey, and workflow builder used to collect, route, and integrate submission data across websites, customer portals, and back-office systems with no-code design and HIPAA-ready configurations. The 123FormBuilder REST API v2 enables programmatic access to forms, fields, submissions, groups, users, and accounts. Clients authenticate by exchanging credentials at POST /token for a JWT and pass the token as a query parameter on subsequent requests. Separate US and EU regional base URLs are provided.
examples:
- key_count: 6
  name: 123FormBuilder Rest Api V2 Account Example
  slug: 123formbuilder-rest-api-v2-account-example
- key_count: 8
  name: 123FormBuilder Rest Api V2 Field Example
  slug: 123formbuilder-rest-api-v2-field-example
- key_count: 11
  name: 123FormBuilder Rest Api V2 Form Example
  slug: 123formbuilder-rest-api-v2-form-example
- key_count: 6
  name: 123FormBuilder Rest Api V2 Group Example
  slug: 123formbuilder-rest-api-v2-group-example
- key_count: 8
  name: 123FormBuilder Rest Api V2 Submission Example
  slug: 123formbuilder-rest-api-v2-submission-example
- key_count: 2
  name: 123FormBuilder Rest Api V2 Token Example
  slug: 123formbuilder-rest-api-v2-token-example
- key_count: 10
  name: 123FormBuilder Rest Api V2 User Example
  slug: 123formbuilder-rest-api-v2-user-example
features:
- description: Drag-and-drop builder with 25+ field types including signature, file upload, formula, and product fields.
  name: No-Code Form Authoring
- description: Break long surveys into multiple pages with conditional logic to control flow.
  name: Multi-Page Forms
- description: Show, hide, or branch fields based on respondent answers.
  name: Conditional Logic
- description: Forward submissions to external endpoints via group-level webhook URLs (max 10 per form).
  name: Webhooks
- description: Manually review and approve submissions before they continue downstream.
  name: Submission Approvals
- description: Diamond and Enterprise tiers offer HIPAA-eligible form configurations for healthcare data collection.
  name: HIPAA-Ready Configurations
- description: Built-in consent fields, data retention controls, and EU regional residency.
  name: GDPR Controls
- description: Separate US (api.123formbuilder.com) and EU (eu-api.123formbuilder.com) base URLs.
  name: Regional Endpoints
- description: Granular per-subuser flags for create/duplicate/delete form, manage groups, and manage users.
  name: Subuser Permissions
- description: Custom form domains, branding removal, and theme editing on Diamond and Enterprise.
  name: White Label
- description: Publish forms in multiple languages from a single source.
  name: Multi-Language Forms
- description: Integrate PayPal, Stripe, Square, Authorize.Net, Braintree, and PayU as form fields.
  name: Payment Collection
finops:
- has_sources: true
  method: generated
  name: 123FormBuilder Finops
  primary_unit: ''
  service_category: SaaS / Online Forms
  slug: 123formbuilder-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/123formbuilder.png
integrations:
- description: Deep Salesforce Cloud integration on Platinum and above.
  name: Salesforce
- description: Sync form submissions to HubSpot CRM contacts and deals.
  name: HubSpot
- description: Add submitters to Mailchimp audiences and trigger automation flows.
  name: Mailchimp
- description: Push contacts and tags into ActiveCampaign for lifecycle marketing.
  name: ActiveCampaign
- description: Sync submissions to Campaign Monitor subscribers.
  name: Campaign Monitor
- description: Collect payments on payment-enabled forms via PayPal.
  name: PayPal
- description: Accept Stripe payments and charge cards from form submissions.
  name: Stripe
- description: Process payments via Square gateway.
  name: Square
- description: Accept Authorize.Net credit card payments.
  name: Authorize.Net
- description: Collect payments via Braintree.
  name: Braintree
- description: Accept PayU payments for global reach.
  name: PayU
- description: Connect to 4,000+ apps via Zapier triggers and actions.
  name: Zapier
- description: Generic webhook URLs registered at the group level for custom downstream processing.
  name: Webhooks
- description: Push leads into Marketo for marketing automation.
  name: Marketo
- description: Mirror form submissions into Google Sheets for analysis.
  name: Google Sheets
- description: Route file upload submissions to Dropbox folders.
  name: Dropbox
- description: Capture form responses as Evernote notes.
  name: Evernote
- description: Sync submissions to Smartsheet rows.
  name: Smartsheet
- description: Create Pipedrive deals from form responses.
  name: Pipedrive
- description: Open Zendesk tickets from form submissions.
  name: Zendesk
- description: Push submissions into Wix Code databases (see github.com/123FormBuilder/wix-code).
  name: Wix
- description: Sync contacts and orders to Shopify.
  name: Shopify
- description: Sync supporters and contacts to NationBuilder.
  name: NationBuilder
- description: Community-maintained Pipedream connector (@pipedream/a123formbuilder) for serverless workflows.
  name: Pipedream
json_schemas:
- name: Account
  property_count: 6
  slug: 123formbuilder-rest-api-v2-account
- name: Field
  property_count: 8
  slug: 123formbuilder-rest-api-v2-field
- name: Form
  property_count: 11
  slug: 123formbuilder-rest-api-v2-form
- name: Group
  property_count: 6
  slug: 123formbuilder-rest-api-v2-group
- name: Submission
  property_count: 8
  slug: 123formbuilder-rest-api-v2-submission
- name: User
  property_count: 10
  slug: 123formbuilder-rest-api-v2-user
json_structures:
- name: 123FormBuilder Rest Api V2 Account Structure
  property_count: 6
  slug: 123formbuilder-rest-api-v2-account-structure
- name: 123FormBuilder Rest Api V2 Field Structure
  property_count: 7
  slug: 123formbuilder-rest-api-v2-field-structure
- name: 123FormBuilder Rest Api V2 Form Structure
  property_count: 11
  slug: 123formbuilder-rest-api-v2-form-structure
- name: 123FormBuilder Rest Api V2 Group Structure
  property_count: 6
  slug: 123formbuilder-rest-api-v2-group-structure
- name: 123FormBuilder Rest Api V2 Submission Structure
  property_count: 8
  slug: 123formbuilder-rest-api-v2-submission-structure
- name: 123FormBuilder Rest Api V2 User Structure
  property_count: 10
  slug: 123formbuilder-rest-api-v2-user-structure
jsonld:
- class_count: 6
  name: 123Formbuilder Context
  property_count: 37
  slug: 123formbuilder-context
layout: provider
modified: '2026-05-28'
name: 123FormBuilder
nav: Providers
network: true
overview: '123FormBuilder publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Accounts API, Forms API, Groups API, and 2 more. Tagged areas include Online Forms, Form Builder, Surveys, Workflows, and Data Collection.


  The 123FormBuilder catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  123FormBuilder''s developer surface includes authentication, documentation, signup flow, pricing, engineering blog, support, and 34 more developer resources.'
plans:
- name: 123FormBuilder Plans Pricing
  plan_count: 5
  slug: 123formbuilder-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 7
  name: 123FormBuilder Rate Limits
  slug: 123formbuilder-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: 123FormBuilder — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: 123formbuilder-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 27
  extends: []
  name: 123FormBuilder API Rules
  rule_count: 27
  severity_counts:
    error: 13
    hint: 0
    info: 0
    warn: 14
  slug: 123formbuilder-rules
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.12
      facet: regulatory
      mean: 19.5
      score: 33.6
      weight: 0.15
    - against: base
      contribution: -5.61
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.91
  coverage:
    artifact_dirs: 30
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 27.3
    contract_quality: 80.9
    developer_ergonomics: 52.3
    discoverability: 66.1
    operational_transparency: 21.4
  open_source:
    applies: true
    score: 0.0
  previous_composite: 51.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 33.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/123formbuilder/123formbuilder-2026-06-20T162300.png
security:
- kind: authentication
  name: 123FormBuilder Authentication
  slug: 123formbuilder-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: 123FormBuilder Domain Security
  slug: 123formbuilder-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: 123FormBuilder Vulnerability Disclosure
  slug: 123formbuilder-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: 123formbuilder
solutions:
- description: HIPAA-ready intake, consent, and patient-survey forms on Diamond/Enterprise.
  name: Healthcare Forms (HIPAA)
- description: Quizzes, course evaluations, and admissions forms with multi-language support.
  name: Education Surveys
- description: Donation forms with payment gateway integration and donor CRM sync.
  name: Nonprofit Donations
- description: Property inquiry forms with CRM and email-marketing integration.
  name: Real Estate Lead Capture
- description: SLA-backed Enterprise tier with SSO, dedicated account manager, and Virtual Database Manager.
  name: Enterprise Workflow
tags:
- Online Forms
- Form Builder
- Surveys
- Workflows
- Data Collection
- Submissions
- Webhook
- HIPAA
- GDPR
- Payments
use_cases:
- description: Capture leads from web forms and route them to CRMs via webhook or native integrations.
  name: Lead Capture and CRM Sync
- description: Run NPS, CSAT, and Likert-scale surveys with conditional follow-up questions.
  name: Customer Feedback and NPS
- description: Collect attendee data, accept payments, and trigger confirmation workflows.
  name: Event Registration and Payment
- description: Capture patient intake data on Diamond/Enterprise configurations with HIPAA-ready settings.
  name: HIPAA-Eligible Intake Forms
- description: Build product configurators with formula fields and route requests to sales teams.
  name: Order and Quote Requests
- description: Standardize HR intake with permission-gated subuser access to specific groups.
  name: Employee and Job Application Forms
- description: Programmatically page submissions via REST API v2 into data warehouses and BI tools.
  name: Survey Data Pipelines
website: https://www.123formbuilder.com
---
