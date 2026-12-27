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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Fundraise Up Agentic Access
  operation_count: 35
  slug: fundraiseup-agentic-access
  summary_line: 35 operations · 17 acting
api_count: 2
apis:
- baseURL: https://api.fundraiseup.com/v1
  baseurl_source: declared
  description: Audit-log events across donations, recurring plans, tributes, and supporters.
  name: Fundraise Up Events API
  phrasing_intents:
  - id: GetEvents
    intent: Track changes to donations and events
    question: How do I see every change made to a donation, not just its current state?
  phrasing_ops: 1
  slug: fundraiseup-events-api
- baseURL: https://api.fundraiseup.com/v1
  baseurl_source: declared
  description: Recurring donation plans modeling a supporter's ongoing giving.
  name: Fundraise Up Recurring Plans API
  phrasing_intents:
  - id: GetRecurringPlans
    intent: List recurring plans
    question: Which recurring plans have I set up for supporters?
  - id: GetRecurringPlan
    intent: Get a recurring plan
    question: What are the details of one recurring plan?
  phrasing_ops: 2
  slug: fundraiseup-recurring-plans-api
- baseURL: https://api.fundraiseup.com/v1
  baseurl_source: declared
  description: Donor records (Fundraise Up calls donors "supporters").
  name: Fundraise Up Supporters API
  phrasing_intents:
  - id: GetSupporters
    intent: List supporters
    question: Who are all the supporters in my Fundraise Up account?
  - id: GetSupporter
    intent: Get a supporter
    question: What are the latest contact details for one supporter?
  phrasing_ops: 2
  slug: fundraiseup-supporters-api
- baseURL: https://api.fundraiseup.com/v1
  baseurl_source: declared
  description: The Access link object represents link that grant supporter access to their Donor Portal.
  name: Fundraise Up Access links API
  phrasing_intents:
  - id: CreateDonorAuthLinkBySupporterId
    intent: Give a supporter a donor portal login link
    question: Can I send a supporter a link that lets them view their donor portal without logging in?
  - id: CreateDonorAuthLinkBySubscriptionId
    intent: Create a donor portal link for a recurring plan
    question: Can I let a supporter edit their recurring donation plan with a link?
  phrasing_ops: 2
  slug: fundraiseup-access-links-api
- baseURL: https://api.fundraiseup.com/v1
  baseurl_source: declared
  description: The Campaign object represents a fundraising campaign. Every donation connects to a campaign. It includes settings such as enabled donation frequencies, designation mode, and status.
  name: Fundraise Up Campaigns API
  phrasing_intents:
  - id: GetCampaigns
    intent: List campaigns
    question: Which campaigns exist in my Fundraise Up account?
  - id: GetCampaign
    intent: Get a campaign
    question: What are the details of one campaign?
  - id: AssignDesignationsToCampaign
    intent: Assign designations to a campaign
    question: How do I attach a designation to a campaign?
  - id: UnassignDesignationsFromCampaign
    intent: Unassign designations from a campaign
    question: How do I remove a designation from a campaign?
  phrasing_ops: 4
  slug: fundraiseup-campaigns-api
- baseURL: https://api.fundraiseup.com/v1
  baseurl_source: declared
  description: The Designation configuration object represents a single designation configuration.
  name: Fundraise Up Designation configurations API
  phrasing_intents:
  - id: GetDesignationConfigurations
    intent: List designation configurations
    question: Which campaigns accept donations to a particular designation?
  - id: GetDesignationConfiguration
    intent: Get one designation configuration
    question: What payment frequencies are allowed for a single designation-campaign combo?
  phrasing_ops: 2
  slug: fundraiseup-designation-configurations-api
- baseURL: https://api.fundraiseup.com/v1
  baseurl_source: declared
  description: The Designation group object represents a container for related designations and other designation groups in your Fundraise Up account.
  name: Fundraise Up Designation groups API
  phrasing_intents:
  - id: GetDesignationGroups
    intent: List designation groups
    question: What designation groups exist in my account?
  - id: GetDesignationGroup
    intent: Get a designation group
    question: How do I look up one designation group by ID?
  - id: AssignDesignationsToGroup
    intent: Assign designations to a group
    question: How do I attach several designations to a designation group at once?
  - id: UnassignDesignationsFromGroup
    intent: Remove designations from a group
    question: How do I detach designations from a designation group?
  phrasing_ops: 4
  slug: fundraiseup-designation-groups-api
- baseURL: https://api.fundraiseup.com/v1
  baseurl_source: declared
  description: The Designation object represents a fund allocation for a donation, such as restricted or unrestricted giving.
  name: Fundraise Up Designations API
  phrasing_intents:
  - id: GetDesignations
    intent: List donation designations
    question: What designations exist in my account for giving to specific causes?
  - id: CreateDesignation
    intent: Create a donation designation
    question: How do I add a new designation for a charity or cause?
  - id: GetDesignation
    intent: Get one donation designation
    question: What is the code and default status of a specific designation?
  - id: UpdateDesignation
    intent: Update a donation designation
    question: Can I rename an existing designation?
  - id: DeleteDesignation
    intent: Delete a donation designation
    question: How do I remove a designation I no longer use?
  - id: BatchCreateDesignations
    intent: Create many designations at once
    question: Can I create up to 100 designations in one request?
  - id: BatchUpdateDesignations
    intent: Update many designations at once
    question: Can I rename or recode up to 100 designations in a single call?
  - id: BatchDeleteDesignations
    intent: Delete many designations at once
    question: Can I remove several designations in one request?
  phrasing_ops: 8
  slug: fundraiseup-designations-api
- baseURL: https://api.fundraiseup.com/v1
  baseurl_source: declared
  description: The Fundraiser object represents a supporter-created fundraising page linked to a campaign. You can create Fundraisers through the API, update them, and retrieve Fundraisers from your account.
  name: Fundraise Up Fundraisers API
  phrasing_intents:
  - id: CreateFundraiser
    intent: Create a fundraiser page
    question: How do I create a supporter-led fundraiser page for a campaign?
  - id: GetFundraisers
    intent: List fundraiser pages
    question: Which supporter-led fundraiser pages exist on my account?
  - id: UpdateFundraiser
    intent: Update a fundraiser page
    question: How do I change the goal or image on an existing fundraiser?
  - id: GetFundraiser
    intent: Get a fundraiser page
    question: What are the details of one fundraiser page?
  phrasing_ops: 4
  slug: fundraiseup-fundraisers-api
- baseURL: https://api.fundraiseup.com/v1
  baseurl_source: declared
  description: The Upgrade link object represents a one-time link that directs a supporter to a page where they can start a recurring plan based on their original one-time donation.
  name: Fundraise Up Upgrade links API
  phrasing_intents:
  - id: CreateUpgradeLink
    intent: Create an upgrade link for a one-time donation
    question: How do I let a donor upgrade a one-time gift to a recurring plan?
  phrasing_ops: 1
  slug: fundraiseup-upgrade-links-api
- baseURL: https://api.fundraiseup.com/v1
  baseurl_source: declared
  description: The Donation object represents a single donation. It can be either a one-time donation or an installment as part of a recurring plan. You can create donations, update donations and associated recurrin
  name: Fundraise Up Donations API
  phrasing_intents:
  - id: CreateDonation
    intent: Create a donation
    question: How do I record a one-time donation through the API?
  - id: GetDonations
    intent: List donations
    question: What donations have been made through our Fundraise Up account?
  - id: UpdateDonation
    intent: Update a donation made through the API
    question: Can I edit a donation that was created through the API?
  - id: GetDonation
    intent: Get a donation
    question: How do I look up one donation by its ID?
  - id: GetDonationFee
    intent: Calculate the processing fee on a donation
    question: What processing fee will be charged on a $100 donation?
  phrasing_ops: 5
  slug: fundraiseup-donations-api
- baseURL: https://api.fundraiseup.com/v1
  baseurl_source: declared
  description: The Subaccount object represents a child account of your Fundraise Up account. You can create subaccounts through the API, update them, and retrieve subaccounts of your account.
  name: Fundraise Up Subaccounts API
  slug: fundraiseup-subaccounts-api
artifact_total: 72
asyncapis:
- description: ''
  name: Fundraiseup Webhooks
  slug: fundraiseup-webhooks
collections:
- collection_type: open
  name: Fundraise Up REST Donations API
  slug: open-fundraiseup-donations-api
- collection_type: open
  name: Fundraise Up REST Donations Donor Portal API
  slug: open-fundraiseup-donor-portal-api
- collection_type: open
  name: Fundraise Up REST Donations Events API
  slug: open-fundraiseup-events-api
- collection_type: open
  name: Fundraise Up REST Donations Recurring Plans API
  slug: open-fundraiseup-recurring-plans-api
- collection_type: open
  name: Fundraise Up REST Donations Supporters API
  slug: open-fundraiseup-supporters-api
- collection_type: open
  name: Fundraise Up REST API
  slug: open-fundraiseup
common:
- group: design
  href: https://artifacts.apis.io/fundraiseup/rules/fundraiseup-rules.yml
  title: ''
  type: Spectral
  url: rules/fundraiseup-rules.yml
- group: design
  href: https://artifacts.apis.io/fundraiseup/json-ld/fundraiseup-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fundraiseup-context.jsonld
- group: design
  href: https://artifacts.apis.io/fundraiseup/vocabulary/fundraiseup-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fundraiseup-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fundraiseup/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fundraiseup/asyncapi/fundraiseup-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fundraiseup-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fundraiseup/data-model/fundraiseup-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fundraiseup-data-model.yml
- group: operate
  href: https://artifacts.apis.io/fundraiseup/changelog/fundraiseup-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fundraiseup-changelog.yml
- group: start
  href: https://artifacts.apis.io/fundraiseup/sandbox/fundraiseup-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fundraiseup-sandbox.yml
- group: design
  href: https://artifacts.apis.io/fundraiseup/errors/fundraiseup-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fundraiseup-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fundraiseup/conformance/fundraiseup-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fundraiseup-conformance.yml
- group: other
  href: https://artifacts.apis.io/fundraiseup/overlays/fundraiseup-access-links-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fundraiseup-access-links-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/fundraiseup/llms/fundraiseup-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fundraiseup-llms.txt
- group: build
  href: https://artifacts.apis.io/fundraiseup/mcp/fundraiseup-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/fundraiseup-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fundraiseup/mcp/fundraiseup-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fundraiseup-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fundraiseup/well-known/fundraiseup-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fundraiseup-well-known.yml
- group: other
  href: https://artifacts.apis.io/fundraiseup/hosts/fundraiseup-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fundraiseup-hosts.yml
- group: build
  href: https://artifacts.apis.io/fundraiseup/integrations/fundraiseup-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/fundraiseup-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fundraiseup/vendors/fundraiseup-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fundraiseup-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fundraiseup.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://fundraiseup.com/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fundraiseup.com/
- group: auth
  title: ''
  type: Security
  url: https://fundraiseup.com/platform/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fundraiseup.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://fundraiseup.com/pricing/
- group: operate
  title: ''
  type: ChangeLog
  url: https://fundraiseup.com/docs/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://fundraiseup.com/docs/onboarding
- group: docs
  title: ''
  type: APIReference
  url: https://fundraiseup.com/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fundraiseup
- group: other
  href: https://artifacts.apis.io/fundraiseup/capabilities/fundraiseup-capability-edges.yml
  title: Fundraise Up Business Capability Map
  type: CapabilityMap
  url: capabilities/fundraiseup-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fundraiseup/agentic-access/fundraiseup-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fundraiseup-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fundraiseup/security/fundraiseup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fundraiseup-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fundraiseup/authentication/fundraiseup-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fundraiseup-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fundraiseup
- group: company
  title: ''
  type: Website
  url: https://fundraiseup.com
- group: docs
  title: ''
  type: Documentation
  url: https://fundraiseup.com/docs/
- group: commercial
  href: https://artifacts.apis.io/fundraiseup/plans/fundraiseup-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fundraiseup-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fundraiseup/rate-limits/fundraiseup-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fundraiseup-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fundraiseup/finops/fundraiseup-finops.yml
  title: ''
  type: FinOps
  url: finops/fundraiseup-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://fundraiseup.com/blog/
- group: other
  href: https://artifacts.apis.io/fundraiseup/ai-catalog/fundraiseup-ai-catalog.yml
  title: ''
  type: AICatalog
  url: ai-catalog/fundraiseup-ai-catalog.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://fundraiseup.com/.well-known/agent-skills/index.json
created: '2026-07-05'
description: Fundraise Up is an online donation and fundraising platform for nonprofits that optimizes the digital giving experience to increase conversion and recurring revenue. Its REST API gives programmatic access to fundraising data - donations, recurring plans, supporters (donors), and an events audit log - so organizations can process offline and non-digital donations through their Fundraise Up account, combine them with online giving, and sync everything to CRMs, BI tools, and data warehouses. The API is resource-oriented, uses JSON-encoded request bodies, and authenticates with an API key over HTTP Bearer. Base URL is https://api.fundraiseup.com/v1.
finops:
- has_sources: true
  method: generated
  name: Fundraise Up Finops
  primary_unit: ''
  service_category: Fundraising and Payments
  slug: fundraiseup-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fundraiseup.png
json_schemas:
- name: AssignDesignationsRequest
  property_count: 2
  slug: fundraiseup-assign-designations-request
- name: AssignDesignationsResponse
  property_count: 2
  slug: fundraiseup-assign-designations-response
- name: BatchAssignDesignationsRequest
  property_count: 2
  slug: fundraiseup-batch-assign-designations-request
- name: BatchAssignDesignationsResponse
  property_count: 2
  slug: fundraiseup-batch-assign-designations-response
- name: BatchCreateDesignationsRequest
  property_count: 2
  slug: fundraiseup-batch-create-designations-request
- name: BatchDeleteDesignationsRequest
  property_count: 2
  slug: fundraiseup-batch-delete-designations-request
- name: BatchUnassignDesignationsRequest
  property_count: 2
  slug: fundraiseup-batch-unassign-designations-request
- name: BatchUnassignDesignationsResponse
  property_count: 2
  slug: fundraiseup-batch-unassign-designations-response
- name: BatchUpdateDesignationsRequest
  property_count: 2
  slug: fundraiseup-batch-update-designations-request
- name: CampaignDetailResponse
  property_count: 12
  slug: fundraiseup-campaign-detail-response
- name: CampaignFullResponse
  property_count: 18
  slug: fundraiseup-campaign-full-response
- name: CampaignsResponse
  property_count: 2
  slug: fundraiseup-campaigns-response
- name: CreateDesignationRequest
  property_count: 3
  slug: fundraiseup-create-designation-request
- name: CreateDonationRequest
  property_count: 13
  slug: fundraiseup-create-donation-request
- name: CreateFundraiserRequest
  property_count: 11
  slug: fundraiseup-create-fundraiser-request
- name: CreateSubaccountRequest
  property_count: 5
  slug: fundraiseup-create-subaccount-request
- name: DesignationConfigurationResponse
  property_count: 6
  slug: fundraiseup-designation-configuration-response
- name: DesignationConfigurationsResponse
  property_count: 2
  slug: fundraiseup-designation-configurations-response
- name: DesignationGroupResponse
  property_count: 3
  slug: fundraiseup-designation-group-response
- name: DesignationGroupsResponse
  property_count: 2
  slug: fundraiseup-designation-groups-response
- name: Designation
  property_count: 7
  slug: fundraiseup-designation
- name: DonationResponse
  property_count: 43
  slug: fundraiseup-donation-response
- name: DonorAuthLinkResponse
  property_count: 1
  slug: fundraiseup-donor-auth-link-response
- name: EventsResponse
  property_count: 2
  slug: fundraiseup-events-response
- name: FundraisersResponse
  property_count: 2
  slug: fundraiseup-fundraisers-response
- name: GetDonorAuthLinkByCustomerKeyBody
  property_count: 1
  slug: fundraiseup-get-donor-auth-link-by-customer-key-body
- name: GetDonorAuthLinkBySubscriptionKeyBody
  property_count: 2
  slug: fundraiseup-get-donor-auth-link-by-subscription-key-body
- name: GetFundraiserResponse
  property_count: 12
  slug: fundraiseup-get-fundraiser-response
- name: RecurringPlanResponse
  property_count: 38
  slug: fundraiseup-recurring-plan-response
- name: RecurringPlansResponse
  property_count: 2
  slug: fundraiseup-recurring-plans-response
- name: Subaccount
  property_count: 8
  slug: fundraiseup-subaccount
- name: SubaccountsResponse
  property_count: 2
  slug: fundraiseup-subaccounts-response
- name: SupporterResponse
  property_count: 15
  slug: fundraiseup-supporter-response
- name: SupportersResponse
  property_count: 2
  slug: fundraiseup-supporters-response
- name: UnassignDesignationsRequest
  property_count: 2
  slug: fundraiseup-unassign-designations-request
- name: UnassignDesignationsResponse
  property_count: 2
  slug: fundraiseup-unassign-designations-response
- name: UpdateDesignationRequest
  property_count: 3
  slug: fundraiseup-update-designation-request
- name: UpdateFundraiserRequest
  property_count: 10
  slug: fundraiseup-update-fundraiser-request
- name: UpdateSubaccountRequest
  property_count: 4
  slug: fundraiseup-update-subaccount-request
- name: UpgradeLinkResponse
  property_count: 1
  slug: fundraiseup-upgrade-link-response
jsonld:
- class_count: 120
  name: Fundraiseup Context
  property_count: 144
  slug: fundraiseup-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.fundraiseup.com over HTTP; 8 tools listed.
  name: Fundraise Up MCP Server
  slug: fundraiseup
modified: '2026-07-05'
name: Fundraise Up
nav: Providers
network: true
overview: 'Fundraise Up publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Events API, Recurring Plans API, Supporters API, and 9 more. Tagged areas include Fundraising, Donations, Non-Profit, Payments, and Recurring Giving.


  The Fundraise Up catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Fundraise Up''s developer surface includes changelog, sandbox, support, pricing, getting-started guide, API reference, authentication, and 34 more developer resources.'
plans:
- name: Fundraise Up Plans Pricing
  plan_count: 2
  slug: fundraiseup-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 3
  name: Fundraise Up Rate Limits
  slug: fundraiseup-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Fundraise Up API Rules
  rule_count: 62
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 9
  slug: fundraiseup-rules
score:
  band: developing
  composite: 53.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.7
      facet: regulatory
      mean: 19.5
      score: 24.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.28
  coverage:
    artifact_dirs: 36
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 73.9
    developer_ergonomics: 56.4
    discoverability: 75.0
    operational_transparency: 57.1
  previous_composite: 53.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fundraiseup/fundraiseup-2026-07-25T215319.png
security:
- kind: authentication
  name: Fundraise Up Authentication
  slug: fundraiseup-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Fundraise Up Domain Security
  slug: fundraiseup-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: fundraiseup-assign-designations-to-group
  slug: fundraiseup-assign-designations-to-group
  url: https://artifacts.apis.io/fundraiseup/skills/fundraiseup-assign-designations-to-group.md
- name: fundraiseup-create-and-retrieve-donation
  slug: fundraiseup-create-and-retrieve-donation
  url: https://artifacts.apis.io/fundraiseup/skills/fundraiseup-create-and-retrieve-donation.md
- name: fundraiseup-create-and-retrieve-fundraiser
  slug: fundraiseup-create-and-retrieve-fundraiser
  url: https://artifacts.apis.io/fundraiseup/skills/fundraiseup-create-and-retrieve-fundraiser.md
- name: fundraiseup-subaccounts-create-and-retrieve
  slug: fundraiseup-subaccounts-create-and-retrieve
  url: https://artifacts.apis.io/fundraiseup/skills/fundraiseup-subaccounts-create-and-retrieve.md
slug: fundraiseup
tags:
- Fundraising
- Donations
- Non-Profit
- Payments
- Recurring Giving
- Donor Management
website: https://fundraiseup.com
---
