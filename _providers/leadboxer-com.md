---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: leadboxer-com Agentic Access
  operation_count: 42
  slug: leadboxer-com-agentic-access
  summary_line: 42 operations · 22 acting
api_count: 3
apis:
- baseURL: https://api.leadboxer.com
  baseurl_source: declared
  description: The Credit Management API from leadboxer-com — 1 operation(s) for credit management.
  name: leadboxer-com Credit Management API
  phrasing_intents:
  - id: getAvailableCreditGrants
    intent: List available credit grants
    question: Which credit grants are available to me?
  phrasing_ops: 1
  slug: leadboxer-com-credit-management-api
- baseURL: https://api.leadboxer.com
  baseurl_source: declared
  description: The Custom Tracking Domains API from leadboxer-com — 4 operation(s) for custom tracking domains.
  name: leadboxer-com Custom Tracking Domains API
  phrasing_intents:
  - id: addCustomTrackingDomain
    intent: Add a custom tracking domain
    question: How do I add a custom tracking domain to a dataset?
  - id: updatedCustomTrackingDomain
    intent: Update a custom tracking domain
    question: Can I change the description of an existing tracking domain?
  - id: validateCustomTrackingDomain
    intent: Validate a custom tracking domain
    question: Can I check that a custom tracking domain is valid before adding it?
  - id: getCustomTrackingDomains
    intent: List custom tracking domains
    question: Which custom tracking domains are set up for a dataset?
  - id: deleteCustomTrackingDomain
    intent: Delete a custom tracking domain
    question: How do I remove a custom tracking domain from a dataset?
  phrasing_ops: 5
  slug: leadboxer-com-custom-tracking-domains-api
- baseURL: https://api.leadboxer.com
  baseurl_source: declared
  description: Manage your datasets. Add, update, delete datasets from your account, configure preferences, and manage form tracking.
  name: leadboxer-com Dataset Management API
  phrasing_intents:
  - id: addDataset
    intent: Create a dataset and share it with users
    question: How do I create a new dataset and add users to it?
  - id: removeDataset
    intent: Delete a dataset
    question: How do I delete a dataset I no longer need?
  - id: updateFormTracking
    intent: Turn form tracking on or off for a dataset
    question: How do I enable form tracking on a dataset?
  - id: updateDatasetName
    intent: Rename a dataset
    question: How do I rename a dataset?
  phrasing_ops: 4
  slug: leadboxer-com-dataset-management-api
- baseURL: https://api.leadboxer.com
  baseurl_source: declared
  description: Manage your Lead.
  name: leadboxer-com Lead Operation API
  phrasing_intents:
  - id: assignLeads
    intent: Assign a lead to a user
    question: How do I assign a lead to a specific user?
  - id: updateLeadTags
    intent: Add or remove tags on a lead
    question: How do I tag a lead with new tags?
  phrasing_ops: 2
  slug: leadboxer-com-leadoperation-api
- baseURL: https://api.leadboxer.com
  baseurl_source: declared
  description: Get your top leads with fine grained filtering criteria.
  name: leadboxer-com Leads API
  phrasing_intents:
  - id: getDatasetExclusions
    intent: List lead exclusion rules for a dataset
    question: Which leads are excluded from a dataset?
  - id: saveDatasetExclusion
    intent: Hide leads from a dataset
    question: How do I hide leads from a dataset?
  - id: deleteDatasetExclusion
    intent: Unhide leads by removing exclusions
    question: How do I stop excluding leads from a dataset?
  - id: users
    intent: List leads in a dataset
    question: What leads are in my dataset?
  - id: getEvents
    intent: List events for a session
    question: What events happened during a visitor's session?
  - id: usersCsv
    intent: Export leads as CSV
    question: Can I download leads as a CSV file?
  - id: getSessions
    intent: List sessions for a lead
    question: What sessions did a lead have?
  - id: leadDetail
    intent: Get a lead's details
    question: What information is stored for a single lead?
  phrasing_ops: 8
  slug: leadboxer-com-leads-api
- baseURL: https://track.leadboxer.com
  baseurl_source: declared
  description: The Log API from leadboxer-com — 1 operation(s) for log.
  name: leadboxer-com Log API
  phrasing_intents:
  - id: get_log
    intent: Look up email tracking activity
    question: Did a specific contact open or click an email I sent?
  phrasing_ops: 1
  slug: leadboxer-com-log-api
- baseURL: https://api.leadboxer.com
  baseurl_source: declared
  description: APIs for IP, Domain and Email lookup operations
  name: leadboxer-com Lookup API
  phrasing_intents:
  - id: lookupDomain
    intent: Look up a company from its domain
    question: Which company owns a given domain name?
  - id: lookupEmail
    intent: Look up a contact from an email address
    question: How do I enrich a person's profile from their email?
  - id: lookupEmailByQuery
    intent: Look up a contact from an email (GET)
    question: Can I get a person's profile from their email address with hints?
  - id: lookupIp
    intent: Look up an IP address
    question: Which organization and ISP owns a given IP address?
  phrasing_ops: 4
  slug: leadboxer-com-lookup-api-api
- baseURL: https://api.leadboxer.com
  baseurl_source: declared
  description: 'Defines and manages which segment is set as default for a given combination of User ID and Dataset ID. A user can have multiple segments under a dataset, but only one of them can be designated as the '
  name: leadboxer-com Segment Preference API
  phrasing_intents:
  - id: getUsersBySegmentIdAndDatasetId
    intent: List users whose default segment is a segment
    question: Which users have a particular segment set as their default?
  - id: saveDefaultSegment
    intent: Set a segment as a user's default
    question: How do I make a segment the default for a list of users?
  - id: deleteDefaultSegment
    intent: Remove a user's default segment
    question: How do I clear a user's default segment?
  phrasing_ops: 3
  slug: leadboxer-com-segment-preference-api
- baseURL: https://api.leadboxer.com
  baseurl_source: declared
  description: Manage your segments. Add, update, delete segments for your datasets etc.
  name: leadboxer-com Segments API
  phrasing_intents:
  - id: getSegments
    intent: List segments for a dataset
    question: Which saved segments exist for a dataset in my account?
  - id: createSegment
    intent: Create a segment with filters
    question: How do I save a segment that filters leads by company name?
  - id: updateSegmentUser
    intent: Share a segment with a user
    question: How do I give another user access to a segment I created?
  - id: updateSegment
    intent: Update a segment's filters or notification
    question: Can I change the filters on a segment I already saved?
  - id: deleteSegment
    intent: Delete a segment
    question: How do I delete a segment I no longer need?
  phrasing_ops: 5
  slug: leadboxer-com-segments-api
- baseURL: https://log.leadboxer.com
  baseurl_source: declared
  description: The Track API API from leadboxer-com — 1 operation(s) for track api.
  name: leadboxer-com Track API
  phrasing_intents:
  - id: get_
    intent: Track a page view or event
    question: How do I track a page view or event from a website?
  phrasing_ops: 1
  slug: leadboxer-com-track-api-api
- baseURL: https://api.leadboxer.com
  baseurl_source: declared
  description: API endpoints for managing users within an account. These operations allow you to create users, update their basic information, manage invitations, retrieve their accessible datasets, and remove users
  name: leadboxer-com User Management API
  phrasing_intents:
  - id: addUser
    intent: Create or associate a user with an account
    question: How do I add a new user to an account and give them access to datasets?
  - id: getUserDatasets
    intent: List datasets a user can access
    question: Which datasets does a given user have access to?
  - id: removeUser
    intent: Remove a user from an account
    question: How do I revoke a user's access to everything on my account?
  - id: resendInvite
    intent: Resend a user's invitation email
    question: How do I resend the invite email to a user who never got it?
  - id: updateName
    intent: Change a user's display name
    question: How do I change a user's name on their account?
  phrasing_ops: 5
  slug: leadboxer-com-user-management-api
- baseURL: https://api.leadboxer.com
  baseurl_source: declared
  description: Manage access to your datasets. Associate/dissociate datasets with users etc.
  name: leadboxer-com User Datasets API
  phrasing_intents:
  - id: getUserDatasets_1
    intent: List a user's datasets
    question: Which datasets does a particular user have access to?
  - id: addUserDataset
    intent: Give a user access to a dataset
    question: How do I let a user work with a dataset?
  - id: removeUserDataset
    intent: Revoke a user's access to a dataset
    question: How do I stop a user from accessing a dataset?
  phrasing_ops: 3
  slug: leadboxer-com-userdatasets-api
artifact_total: 48
common:
- group: other
  href: https://artifacts.apis.io/leadboxer-com/capabilities/leadboxer-com-capability-edges.yml
  title: leadboxer-com Business Capability Map
  type: CapabilityMap
  url: capabilities/leadboxer-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/leadboxer-com/agentic-access/leadboxer-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/leadboxer-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/leadboxer-com/rate-limits/leadboxer-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/leadboxer-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/leadboxer-com/plans/leadboxer-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leadboxer-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/leadboxer-com/rules/leadboxer-com-rules.yml
  title: ''
  type: Spectral
  url: rules/leadboxer-com-rules.yml
- group: design
  href: https://artifacts.apis.io/leadboxer-com/json-ld/leadboxer-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/leadboxer-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/leadboxer-com/vocabulary/leadboxer-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/leadboxer-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/leadboxer-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/leadboxer-com/data-model/leadboxer-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leadboxer-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/leadboxer-com/changelog/leadboxer-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/leadboxer-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/leadboxer-com/authentication/leadboxer-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leadboxer-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/leadboxer-com/errors/leadboxer-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/leadboxer-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/leadboxer-com/conformance/leadboxer-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leadboxer-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/leadboxer-com/llms/leadboxer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leadboxer-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/leadboxer-com/mcp/leadboxer-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/leadboxer-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/leadboxer-com/well-known/leadboxer-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leadboxer-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/leadboxer-com/hosts/leadboxer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leadboxer-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/leadboxer-com/vendors/leadboxer-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leadboxer-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.leadboxer.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/leadboxer
- group: auth
  href: https://artifacts.apis.io/leadboxer-com/security/leadboxer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leadboxer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leadboxer.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.leadboxer.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.leadboxer.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developers.leadboxer.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.leadboxer.com/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.leadboxer.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.leadboxer.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.leadboxer.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.leadboxer.com/resources/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.leadboxer.com/resources/privacy
- group: start
  title: ''
  type: SignUp
  url: https://app.leadboxer.com/sign-up
- group: commercial
  href: https://artifacts.apis.io/leadboxer-com/terms/leadboxer-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/leadboxer-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/leadboxer-com/privacy/leadboxer-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/leadboxer-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/leadboxer-com/eligibility/leadboxer-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/leadboxer-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/leadboxer-com/data-license/leadboxer-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/leadboxer-com-data-license.yml
created: '2026-10-30'
description: LeadBoxer provides a B2B signals platform that captures website and email activity to identify and enrich company profiles. Its API offers IP, email, website tracking, server‑side events, and data enrichment endpoints, enabling SaaS builders, RevOps teams, and agencies to integrate real‑time lead intelligence into their workflows.
finops:
- has_sources: true
  method: derived
  name: leadboxer-com Finops
  primary_unit: ''
  service_category: ''
  slug: leadboxer-com-finops
  template: true
image: https://framerusercontent.com/images/MiIImBTHBqtHCrelllmZDJyxvrk.png
json_schemas:
- name: AddDataset
  property_count: 5
  slug: leadboxer-com-add-dataset
- name: AddUserDataset
  property_count: 4
  slug: leadboxer-com-add-user-dataset
- name: AddUser
  property_count: 8
  slug: leadboxer-com-add-user
- name: ContactProfileDetails
  property_count: 9
  slug: leadboxer-com-contact-profile-details
- name: CreateResponseDTOString
  property_count: 1
  slug: leadboxer-com-create-response-dtostring
- name: CreateSegmentRequest
  property_count: 28
  slug: leadboxer-com-create-segment-request
- name: CustomTrackingDomainValidationResponse
  property_count: 4
  slug: leadboxer-com-custom-tracking-domain-validation-response
- name: DomainOrganizationDetails
  property_count: 17
  slug: leadboxer-com-domain-organization-details
- name: GetAllResponseAccountUserDatasetDTO
  property_count: 2
  slug: leadboxer-com-get-all-response-account-user-dataset-dto
- name: GetAllResponseCreditGrantDTO
  property_count: 2
  slug: leadboxer-com-get-all-response-credit-grant-dto
- name: GetAllResponseDatasetTypeExclusionResponse
  property_count: 2
  slug: leadboxer-com-get-all-response-dataset-type-exclusion-response
- name: GetAllResponseLong
  property_count: 2
  slug: leadboxer-com-get-all-response-long
- name: GetAllResponseMapStringObject
  property_count: 2
  slug: leadboxer-com-get-all-response-map-string-object
- name: GetAllResponse
  property_count: 2
  slug: leadboxer-com-get-all-response
- name: GetAllResponseUserDatasetDTO
  property_count: 2
  slug: leadboxer-com-get-all-response-user-dataset-dto
- name: IpLookupDetails
  property_count: 15
  slug: leadboxer-com-ip-lookup-details
- name: LeadAssignRequest
  property_count: 3
  slug: leadboxer-com-lead-assign-request
- name: LeadTagsUpdateRequest
  property_count: 3
  slug: leadboxer-com-lead-tags-update-request
- name: RemoveDatasetExclusion
  property_count: 3
  slug: leadboxer-com-remove-dataset-exclusion
- name: RemoveUserDataset
  property_count: 2
  slug: leadboxer-com-remove-user-dataset
- name: SaveDatasetExclusion
  property_count: 3
  slug: leadboxer-com-save-dataset-exclusion
- name: SegmentPreferenceRequest
  property_count: 3
  slug: leadboxer-com-segment-preference-request
- name: UpdateSegmentRequest
  property_count: 26
  slug: leadboxer-com-update-segment-request
- name: UpdateUserName
  property_count: 2
  slug: leadboxer-com-update-user-name
jsonld:
- class_count: 51
  name: Leadboxer Com Context
  property_count: 146
  slug: leadboxer-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at developers.leadboxer.com.
  name: leadboxer-com MCP Server
  slug: leadboxer-com-mcp-yml
modified: '2026-10-30'
name: leadboxer-com
nav: Providers
network: true
overview: 'leadboxer-com publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Credit Management API, Custom Tracking Domains API, Dataset Management API, and 9 more. Tagged areas include B2B, Lead Enrichment, Marketing, and Data.


  The leadboxer-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  leadboxer-com''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 29 more developer resources.'
plans:
- name: leadboxer-com Plans Pricing
  plan_count: 4
  slug: leadboxer-com-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 30
  name: leadboxer-com Rate Limits
  slug: leadboxer-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: leadboxer-com API Rules
  rule_count: 19
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 10
  slug: leadboxer-com-rules
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.29
  coverage:
    artifact_dirs: 38
    catalog_earned: 84.8
    catalog_earned_first_party: 24.0
    catalog_gap: 30.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 78.7
    developer_ergonomics: 48.1
    discoverability: 71.7
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/leadboxer-com/leadboxer-com-2026-11-03T134735.png
security:
- kind: authentication
  name: leadboxer-com Authentication
  slug: leadboxer-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: leadboxer-com Domain Security
  slug: leadboxer-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: get-dataset-exclusions
  slug: leadboxer-com-get-dataset-exclusions
  url: https://artifacts.apis.io/leadboxer-com/skills/leadboxer-com-get-dataset-exclusions.md
- name: lookup-email
  slug: leadboxer-com-lookup-email
  url: https://artifacts.apis.io/leadboxer-com/skills/leadboxer-com-lookup-email.md
- name: save-dataset-exclusion
  slug: leadboxer-com-save-dataset-exclusion
  url: https://artifacts.apis.io/leadboxer-com/skills/leadboxer-com-save-dataset-exclusion.md
slug: leadboxer-com
tags:
- B2B
- Lead Enrichment
- Marketing
- Data
website: https://leadboxer.com/
---
