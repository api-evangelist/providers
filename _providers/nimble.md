---
access_model:
  confidence: high
  label: Self-service with free trial
  onboarding: unknown
  pricing: paid
  public: true
  source:
  - https://www.nimble.com/pricing/
  - https://support.nimble.com/en/articles/502755-nimble-api-access
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 70
  human_in_the_loop: 0
  name: Nimble Agentic Access
  operation_count: 96
  slug: nimble-agentic-access
  summary_line: 96 operations · 70 acting
api_count: 1
apis:
- baseURL: https://app.nimble.com
  baseurl_source: declared
  description: Account activity stream — list activities across contacts and deals, walked with a next_tstamp timestamp cursor. 1 operation(s).
  name: Nimble Activities API
  phrasing_intents:
  - id: list-activities
    intent: List activities
    question: What meetings and calls are scheduled for me today?
  phrasing_ops: 1
  slug: nimble-activities-api
- baseURL: https://app.nimble.com
  baseurl_source: declared
  description: Contact records — the Nimble platform root object. Create, read, update and delete person and company contacts, search them with keyword or the advanced JSON query syntax, manage notes and tags. Conta
  name: Nimble Contacts API
  phrasing_intents:
  - id: delete-contacts-list-2
    intent: Delete contacts matching a search query
    question: How do I bulk delete contacts that match an advanced search query?
  - id: list-contacts
    intent: List contacts matching a keyword or query
    question: How do I find contacts whose name or email contains a keyword?
  - id: list-contacts-ids
    intent: List only contact IDs
    question: How do I get just the IDs of contacts matching a keyword, faster than a full list?
  - id: list-contacts-for-identifiers
    intent: Look up contacts by ID
    question: How do I fetch several contacts by their IDs?
  - id: post-contact
    intent: Create a contact
    question: How do I create a new company contact, and what is required for a company record?
  - id: delete-contact
    intent: Delete a contact
    question: How do I delete a single contact by its ID?
  - id: get-contact
    intent: Get a contact's details
    question: How do I read the full details of one contact by its ID?
  - id: put-contact
    intent: Update a contact
    question: How do I update the fields of an existing contact?
  phrasing_ops: 19
  slug: nimble-contacts-api
- baseURL: https://app.nimble.com
  baseurl_source: declared
  description: User-definable contact field schema — fields, choice option lists, field groups and tabs, plus primary-value marks on multi-valued fields. The field set differs per account and must be read before wri
  name: Nimble Contacts Fields API
  phrasing_intents:
  - id: list-company-contacts-fields
    intent: List company contact fields
    question: What custom fields are defined for company contacts?
  - id: post-contact-field
    intent: Create a custom field on company contacts
    question: How do I add a custom field to company contact records?
  - id: delete-contact-field
    intent: Delete a contact field
    question: How do I delete a custom field from the contacts list?
  - id: put-contact-field
    intent: Update a company contact field
    question: How do I rename an existing company contact field?
  - id: create-contacts-fields-group
    intent: Create a group for company contact fields
    question: How do I group company contact fields together?
  - id: delete-contacts-fields-group
    intent: Delete a company contact fields group
    question: How do I delete a company contact fields group?
  - id: put-contacts-fields-group
    intent: Update a company contact fields group
    question: How do I rename a company contact fields group?
  - id: post-contacts-fields-tab
    intent: Create a tab for company contact fields
    question: How do I add a new tab to company contact fields?
  phrasing_ops: 15
  slug: nimble-contacts-fields-api
- baseURL: https://app.nimble.com
  baseurl_source: declared
  description: Contact pipelines — the lead-progression surface for contacts, distinct from deal pipelines. 8 operation(s).
  name: Nimble Contacts Pipelines API
  phrasing_intents:
  - id: list-available-contacts-pipelines
    intent: List contact pipelines
    question: Which pipelines can I view for contacts?
  - id: mark-lead-exited-successful
    intent: Exit a lead to won
    question: How do I mark a lead as won in a pipeline?
  - id: put-lead-exit-successful
    intent: Update a won exit transition
    question: How do I record notes on a lead that exited to won?
  - id: mark-lead-exited-unsuccessfully
    intent: Exit a lead to lost
    question: How do I mark a lead as lost in a pipeline?
  - id: put-lead-exit-unsuccessful
    intent: Update a lost exit transition
    question: How do I record why a lead was lost?
  - id: move-lead
    intent: Move a lead to a pipeline stage
    question: How do I move a lead into a pipeline stage?
  - id: undo-lead-transition
    intent: Undo a won or lost transition
    question: Can I undo a lead that was marked won or lost?
  - id: delete-lead-transitions
    intent: Clear a lead's transitions in a pipeline run
    question: How do I clear all transitions a lead made in one pipeline run?
  phrasing_ops: 8
  slug: nimble-contacts-pipelines-api
- baseURL: https://app.nimble.com
  baseurl_source: declared
  description: Deals on the /api/v2 surface — create, update and delete deals, attach notes and files, manage deal tags, list overdue activity and read the won-last-month rollup. 18 operation(s).
  name: Nimble Deals API
  phrasing_intents:
  - id: list-user-deals
    intent: List my deals
    question: What deals do I have open in Nimble?
  - id: create-new-deal
    intent: Create a deal
    question: How do I create a new deal in a pipeline and stage?
  - id: list-deals-tags
    intent: List deal tags
    question: Which tags are used on deals?
  - id: post-deals-tags
    intent: Tag deals
    question: How do I tag several deals at once?
  - id: put-deals-tag
    intent: Rename a deal tag
    question: Can I rename an existing deal tag?
  - id: delete-deals-tag
    intent: Delete a deal tag
    question: How do I delete a deal tag?
  - id: get-won-last-month-deals-sum
    intent: Sum deals won last month
    question: How much deal value did I close last month?
  - id: get-deal
    intent: Get a deal
    question: What are the details of one deal?
  phrasing_ops: 18
  slug: nimble-deals-api
- baseURL: https://app.nimble.com
  baseurl_source: declared
  description: Deal field surface — the user deal field list and the column catalogue backing Nimble's deal listing views. 2 operation(s).
  name: Nimble Deals Fields API
  phrasing_intents:
  - id: list-column-catalogue
    intent: List deal column groups and columns
    question: What column groups and columns are available for deals?
  - id: list-all-user-deals-fields
    intent: List deal standard and pipeline fields
    question: What standard deal fields and pipeline fields does my user have?
  phrasing_ops: 2
  slug: nimble-deals-fields-api
- baseURL: https://app.nimble.com
  baseurl_source: declared
  description: Deal pipelines and stages — create and reshape pipelines, add and archive stages, set lost reasons, and read the deal book grouped by stage or by owner. 13 operation(s).
  name: Nimble Deals Pipelines API
  phrasing_intents:
  - id: list-deals-pipelines
    intent: List deal pipelines
    question: Which deal pipelines exist in my account?
  - id: post-deals-pipelines
    intent: Create a deal pipeline
    question: How do I create a new sales pipeline with stages and a color?
  - id: get-deals-pipeline
    intent: Get a deal pipeline
    question: What stages and lost reasons does a particular pipeline have?
  - id: put-deals-pipeline
    intent: Rename or recolor a deal pipeline
    question: Can I rename a deal pipeline or change its color?
  - id: delete-deals-pipeline
    intent: Delete a deal pipeline
    question: What happens to deals when I delete a pipeline?
  - id: list-pipeline-deals-by-stages
    intent: List deals in a pipeline by stage
    question: How do I see all deals in each stage of a pipeline?
  - id: list-pipeline-deals-by-owner
    intent: List a pipeline's deals grouped by owner
    question: Which deals in a pipeline belong to which owner?
  - id: mark-deals-pipeline-archived
    intent: Archive a deal pipeline
    question: How do I archive a sales pipeline?
  phrasing_ops: 13
  slug: nimble-deals-pipelines-api
- baseURL: https://app.nimble.com
  baseurl_source: declared
  description: Per-pipeline deal custom fields — fields, choice lists and field groups scoped to a single deal pipeline. 9 operation(s).
  name: Nimble Deals Pipelines Fields API
  phrasing_intents:
  - id: post-deals-pipeline-field
    intent: Add a custom field to a deals pipeline
    question: How do I add a custom field to a deals pipeline?
  - id: put-deals-pipeline-field
    intent: Update a custom field in a deals pipeline
    question: Can I rename or reposition an existing custom field in a deals pipeline?
  - id: delete-deals-pipeline-field
    intent: Delete a custom field from a deals pipeline
    question: How do I remove a custom field from a deals pipeline?
  - id: post-deals-pipeline-field-choice
    intent: Add a choice to a deals pipeline field
    question: How do I add a new option to a deals pipeline field?
  - id: put-deals-pipeline-field-choice
    intent: Update a choice in a deals pipeline field
    question: Can I rename an existing choice in a deals pipeline field?
  - id: delete-deals-pipeline-field-choice
    intent: Delete a choice from a deals pipeline field
    question: How do I remove an option from a deals pipeline field?
  - id: post-deals-pipeline-group
    intent: Create a group in a deals pipeline
    question: How do I group fields together in a deals pipeline?
  - id: put-deals-pipeline-fields-group
    intent: Rename or reorder a deals pipeline group
    question: Can I rename an existing group in a deals pipeline?
  phrasing_ops: 9
  slug: nimble-deals-pipelines-fields-api
- baseURL: https://app.nimble.com
  baseurl_source: declared
  description: Lead transitions through contact pipelines — move a lead between stages, mark it exited successfully or unsuccessfully, and undo a transition. 7 operation(s).
  name: Nimble Leads API
  phrasing_intents:
  - id: mark-lead-exited-successful
    intent: Mark a lead as won in a pipeline (POST)
    question: How do I record a lead as won in a pipeline with a POST request?
  - id: put-lead-exit-successful
    intent: Mark a lead's successful exit transition (PUT)
    question: Can I update the notes on a lead's successful exit transition with a PUT request?
  - id: mark-lead-exited-unsuccessfully
    intent: Mark a lead as lost from a pipeline
    question: How do I record that a lead fell out of a pipeline?
  - id: put-lead-exit-unsuccessful
    intent: Update a lead's unsuccessful exit transition (PUT)
    question: Can I edit the notes on a lead's unsuccessful exit transition with a PUT request?
  - id: move-lead
    intent: Move a lead to a pipeline stage
    question: How do I move a lead to a different stage in a pipeline?
  - id: undo-lead-transition
    intent: Undo a lead's won or lost transition
    question: Can I undo a lead's transition to won or lost?
  - id: delete-lead-transitions
    intent: Clear a lead's transitions in a pipeline run
    question: How do I clear all transitions a lead made in one pipeline run?
  phrasing_ops: 7
  slug: nimble-leads-api
- baseURL: https://app.nimble.com
  baseurl_source: declared
  description: Message drafts — list and create draft messages. 2 operation(s).
  name: Nimble Messages API
  phrasing_intents:
  - id: list-messages-drafts
    intent: List my draft messages
    question: Which draft messages have I saved but not sent?
  - id: post-message-draft
    intent: Save a draft email to send later
    question: Can I save an email as a draft before sending it?
  phrasing_ops: 2
  slug: nimble-messages-api
- baseURL: https://app.nimble.com
  baseurl_source: declared
  description: Task creation against contacts. 1 operation(s).
  name: Nimble Tasks API
  phrasing_intents:
  - id: post-task
    intent: Create a task
    question: How do I create a follow-up task for a contact?
  phrasing_ops: 1
  slug: nimble-tasks-api
- baseURL: https://app.nimble.com
  baseurl_source: declared
  description: The authenticated user record — the credential-verification endpoint. 1 operation(s).
  name: Nimble Users API
  phrasing_intents:
  - id: get-myself
    intent: Get my own user profile
    question: Which user am I authenticated as?
  phrasing_ops: 1
  slug: nimble-users-api
artifact_total: 35
collections:
- collection_type: open
  name: Nimble CRM Contacts API
  slug: open-nimble-contacts-api
- collection_type: open
  name: Nimble CRM Contacts Deals API
  slug: open-nimble-deals-api
- collection_type: open
  name: Nimble CRM Contacts Fields API
  slug: open-nimble-fields-api
- collection_type: open
  name: Nimble CRM Contacts Messages API
  slug: open-nimble-messages-api
- collection_type: open
  name: Nimble CRM Contacts Notes API
  slug: open-nimble-notes-api
- collection_type: open
  name: Nimble CRM Contacts Pipelines API
  slug: open-nimble-pipelines-api
- collection_type: open
  name: Nimble CRM Contacts Users API
  slug: open-nimble-users-api
- collection_type: open
  name: Nimble CRM API
  slug: open-nimble
common:
- group: agent
  href: https://artifacts.apis.io/nimble/mcp/nimble-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/nimble-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/nimble/capabilities/nimble-capability-edges.yml
  title: Nimble Business Capability Map
  type: CapabilityMap
  url: capabilities/nimble-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.nimble.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.nimble.com/developers/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://www.nimble.com/developers/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://www.nimble.com/developers/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://support.nimble.com/en/articles/502755-nimble-api-access
- group: operate
  title: ''
  type: Support
  url: https://support.nimble.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.nimble.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.nimble.com/blog/feed/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nimble.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.nimble.com/register/business_trial/
- group: start
  title: ''
  type: Login
  url: https://app.nimble.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nimble.com/company/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nimble.com/company/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nimble.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.nimble.com/marketplace/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nimblecrm
- group: auth
  href: https://artifacts.apis.io/nimble/authentication/nimble-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nimble-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nimble/scopes/nimble-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nimble-scopes.yml
- group: design
  href: https://artifacts.apis.io/nimble/conventions/nimble-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nimble-conventions.yml
- group: design
  href: https://artifacts.apis.io/nimble/errors/nimble-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nimble-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nimble/lifecycle/nimble-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nimble-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/nimble/rate-limits/nimble-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nimble-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nimble/plans/nimble-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nimble-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nimble/data-model/nimble-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nimble-data-model.yml
- group: design
  href: https://artifacts.apis.io/nimble/conformance/nimble-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nimble-conformance.yml
- group: build
  href: https://artifacts.apis.io/nimble/packages/nimble-packages.yml
  title: ''
  type: Packages
  url: packages/nimble-packages.yml
- group: agent
  href: https://artifacts.apis.io/nimble/mcp/nimble-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/nimble-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nimble/llms/nimble-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nimble-llms.txt
- group: agent
  href: https://artifacts.apis.io/nimble/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/nimble/agentic-access/nimble-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nimble-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nimble/security/nimble-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nimble-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/nimble/terms/nimble-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nimble-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nimble/privacy/nimble-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nimble-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nimble/eligibility/nimble-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nimble-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nimble/ai-preferences/nimble-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nimble-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nimble/data-license/nimble-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nimble-data-license.yml
created: '2026-05-11'
description: Nimble is a relationship-focused CRM that unifies contacts, communications, social profiles, calendar and email into a single shared record for small businesses and whole-company teams. Founded in 2010 by GoldMine co-founder Jon Ferrara and headquartered in Santa Monica, California, the platform combines contact management, sales pipelines, email marketing, sequences, web forms, web chat and workflow automation, and enriches contact profiles automatically from email, calendar, social and web data. Nimble publishes a full OpenAPI 3.0.0 contract for its REST API — 89 operations over contacts, user-definable contact fields, contact and deal pipelines, deals, leads, activities, tasks and messages — authenticated with an account API key or OAuth 2.0 authorization_code.
finops:
- has_sources: true
  method: derived
  name: Nimble Finops
  primary_unit: ''
  service_category: ''
  slug: nimble-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nimble.png
layout: provider
modified: '2026-08-13'
name: Nimble
nav: Providers
network: true
overview: 'Nimble publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Activities API, Contacts API, Contacts Fields API, and 9 more. Tagged areas include CRM, Sales, Contact Management, Relationship Management, and Marketing Automation.


  The Nimble catalog on APIs.io includes 1 Spectral governance ruleset.


  Nimble''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 31 more developer resources.'
plans:
- name: Nimble Plans Pricing
  plan_count: 1
  slug: nimble-plans-pricing
- name: Nimble Price Estimates
  plan_count: 0
  slug: nimble-price-estimates
random_paper: 31
rate_limits:
- limit_count: 0
  name: Nimble Rate Limits
  slug: nimble-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Nimble API Rules
  rule_count: 53
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 9
  slug: nimble-rules
scopes:
- name: Nimble Scopes
  scope_count: 3
  slug: nimble-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 53.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.43
      facet: regulatory
      mean: 15.1
      score: 31.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.96
  coverage:
    artifact_dirs: 38
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 58.2
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 53.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nimble/nimble-2026-08-17T124228.png
security:
- kind: authentication
  name: Nimble Authentication
  slug: nimble-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Nimble Domain Security
  slug: nimble-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 6
skills:
- name: Authenticate against the Nimble CRM API and verify access
  slug: nimble-authenticate-and-verify
  url: https://artifacts.apis.io/nimble/skills/nimble-authenticate-and-verify.md
- name: Create and enrich a Nimble contact
  slug: nimble-create-and-enrich-contact
  url: https://artifacts.apis.io/nimble/skills/nimble-create-and-enrich-contact.md
- name: Manage Nimble custom contact fields
  slug: nimble-manage-custom-fields
  url: https://artifacts.apis.io/nimble/skills/nimble-manage-custom-fields.md
- name: Move a deal through a Nimble pipeline
  slug: nimble-manage-deal-pipeline
  url: https://artifacts.apis.io/nimble/skills/nimble-manage-deal-pipeline.md
- name: Progress a lead through a Nimble contact pipeline
  slug: nimble-progress-leads
  url: https://artifacts.apis.io/nimble/skills/nimble-progress-leads.md
- name: Search Nimble contacts with the advanced query syntax
  slug: nimble-search-contacts
  url: https://artifacts.apis.io/nimble/skills/nimble-search-contacts.md
slug: nimble
tags:
- CRM
- Sales
- Contact Management
- Relationship Management
- Marketing Automation
- Pipeline Management
- Small Business
- Email Marketing
- Sales Automation
- Lead Management
website: https://www.nimble.com
---
