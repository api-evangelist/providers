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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: Craft.io Agentic Access
  operation_count: 58
  slug: craft-io-agentic-access
  summary_line: 58 operations · 25 acting
api_count: 1
apis:
- description: REST API providing access to workspace data including work items, custom fields, terminology, initiatives, products, epics, features, and stories within Craft.io product workspaces.
  name: Craft.io Workspace API
  slug: craftio-workspace-api
- description: REST API providing access to portfolio data including portfolio items, portfolio custom fields, and terminology for enterprise product portfolio management.
  name: Craft.io Portfolio API
  slug: craftio-portfolio-api
- description: REST API for managing customer feedback portals, including listing portals and categories, retrieving feedback items, and submitting new feedback via POST requests.
  name: Craft.io Feedback Portal API
  slug: craftio-feedback-portal-api
- baseURL: https://api.craft.io
  baseurl_source: declared
  description: Feedback items are the main building blocks of your product’s feedback process.
  name: Craft.io Feedback items API
  slug: craft-io-feedback-items-api
- baseURL: https://api.craft.io
  baseurl_source: declared
  description: Feedback portals are the areas where various stakeholders submit their product related feedbacks
  name: Craft.io Feedback Portals API
  slug: craft-io-feedback-portals-api
- baseURL: https://api.craft.io
  baseurl_source: declared
  description: The Introspection API from Craft.io — 1 operation(s) for introspection.
  name: Craft.io Introspection API
  slug: craft-io-introspection-api
- baseURL: https://api.craft.io
  baseurl_source: declared
  description: The Portfolios API from Craft.io — 3 operation(s) for portfolios.
  name: Craft.io Portfolios API
  slug: craft-io-portfolios-api
- baseURL: https://api.craft.io
  baseurl_source: declared
  description: Work items are the main building blocks of your product’s roadmap, and include Products, Epics, Features and Sub Features.<br /> OKRs are the goal-setting framework of your product’s roadmap, and incl
  name: Craft.io Work Items and OKRs API
  slug: craft-io-work-items-and-okrs-api
- baseURL: https://api.craft.io
  baseurl_source: declared
  description: Workspaces are the areas where product teams are managing the full lifecycle of their products
  name: Craft.io Workspaces API
  slug: craft-io-workspaces-api
- baseURL: https://api.craft.io
  baseurl_source: declared
  description: The Views API from Craft.io — 6 operation(s) for views.
  name: Craft.io Views API
  slug: craft-io-views-api
artifact_total: 78
collections:
- collection_type: open
  name: Craft.io Feedback Portal Feedback items API
  slug: open-craft-io-feedback-items-api
- collection_type: open
  name: Craft.io Feedback Portal Feedback items Feedback Portals API
  slug: open-craft-io-feedback-portals-api
- collection_type: open
  name: Craft.io Feedback Portal Feedback items Introspection API
  slug: open-craft-io-introspection-api
- collection_type: open
  name: Craft.io Feedback Portal Feedback items Portfolios API
  slug: open-craft-io-portfolios-api
- collection_type: open
  name: Craft.io Feedback Portal Feedback items Work Items and OKRs API
  slug: open-craft-io-work-items-and-okrs-api
- collection_type: open
  name: Craft.io Feedback Portal Feedback items Workspaces API
  slug: open-craft-io-workspaces-api
common:
- group: other
  href: https://artifacts.apis.io/craft-io/capabilities/craft-io-capability-edges.yml
  title: Craft.io Business Capability Map
  type: CapabilityMap
  url: capabilities/craft-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/craft-io/agentic-access/craft-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/craft-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/craft-io/security/craft-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/craft-io-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/craft-io/authentication/craft-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/craft-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://craft.io/
- group: docs
  title: ''
  type: Documentation
  url: https://help.craft.io/en/articles/8385550-craft-io-public-apis-for-workspace-portfolio-and-feedback-portal
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/io-craft-org
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/craft.io
- group: company
  title: ''
  type: Blog
  url: https://craft.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://craft.io/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://craftio.statuspage.io/
- group: other
  title: ''
  type: X
  url: https://x.com/createwithcraft
- group: commercial
  href: https://artifacts.apis.io/craft-io/plans/craft-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/craft-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/craft-io/rate-limits/craft-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/craft-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/craft-io/finops/craft-io-finops.yml
  title: ''
  type: FinOps
  url: finops/craft-io-finops.yml
created: '2026-06-13'
description: Craft.io is a product management platform with a REST API for managing product backlog, specifications, OKRs, roadmaps, and customer feedback across product teams. The public API provides enterprise customers programmatic access to workspace, portfolio, and feedback portal data, enabling integration with BI tools and organizational communication channels.
examples:
- key_count: 43
  name: Craft.io Getitemflat 200 Example
  slug: craft-io-getitemflat-200-example
- key_count: 2
  name: Craft.io Getitemsflat 200 Example
  slug: craft-io-getitemsflat-200-example
- key_count: 3
  name: Craft.io Postidea 200 Example
  slug: craft-io-postidea-200-example
- key_count: 3
  name: Craft.io Postplainidea 200 Example
  slug: craft-io-postplainidea-200-example
finops:
- has_sources: false
  method: generated
  name: Craft.io Finops
  primary_unit: ''
  service_category: ''
  slug: craft-io-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/craft-io.png
json_schemas:
- name: ApiKeyIntrospection
  property_count: 5
  slug: craft-io-apikeyintrospection
- name: Assignee
  property_count: 3
  slug: craft-io-assignee
- name: BaseFeedbackItem
  property_count: 16
  slug: craft-io-basefeedbackitem
- name: Category
  property_count: 2
  slug: craft-io-category
- name: ConnectionUpdateRequest
  property_count: 5
  slug: craft-io-connectionupdaterequest
- name: CustomField
  property_count: 6
  slug: craft-io-customfield
- name: CustomFieldOption
  property_count: 4
  slug: craft-io-customfieldoption
- name: CustomFieldValue
  property_count: 5
  slug: craft-io-customfieldvalue
- name: Dependency
  property_count: 5
  slug: craft-io-dependency
- name: DevToolKeyList
  property_count: 6
  slug: craft-io-devtoolkeylist
- name: Entity
  property_count: 2
  slug: craft-io-entity
- name: EntityId
  property_count: 1
  slug: craft-io-entityid
- name: EntityParent
  property_count: 4
  slug: craft-io-entityparent
- name: EntityWithDates
  property_count: 4
  slug: craft-io-entitywithdates
- name: EntityWithTerminology
  property_count: 3
  slug: craft-io-entitywithterminology
- name: FeedbackItem
  property_count: 0
  slug: craft-io-feedbackitem
- name: FeedbackItemsPaginated_FeedbackItem_
  property_count: 2
  slug: craft-io-feedbackitemspaginated-feedbackitem-
- name: FeedbackLink
  property_count: 5
  slug: craft-io-feedbacklink
- name: FeedbackPortal
  property_count: 5
  slug: craft-io-feedbackportal
- name: FormCustomField
  property_count: 7
  slug: craft-io-formcustomfield
- name: GeneralErrorResponse
  property_count: 1
  slug: craft-io-generalerrorresponse
- name: IdeaRequest
  property_count: 8
  slug: craft-io-idearequest
- name: Initiative
  property_count: 0
  slug: craft-io-initiative
- name: Item
  property_count: 37
  slug: craft-io-item
- name: ItemCreate
  property_count: 25
  slug: craft-io-itemcreate
- name: ItemFlat
  property_count: 50
  slug: craft-io-itemflat
- name: ItemsPaginated_Initiative_
  property_count: 2
  slug: craft-io-itemspaginated-initiative-
- name: ItemsPaginated_Item_
  property_count: 2
  slug: craft-io-itemspaginated-item-
- name: ItemsPaginated_ItemFlat_
  property_count: 2
  slug: craft-io-itemspaginated-itemflat-
- name: ItemUpdate
  property_count: 24
  slug: craft-io-itemupdate
- name: LinkedItem
  property_count: 4
  slug: craft-io-linkeditem
- name: Omit_Item.workspaceId-or-initiativeId-or-sprint-or-quarter-or-assignee-or-storyPoints-or-estimatedHours-or-objective-or-keyResult-or-persona-or-personas-or-parent-or-labels-or-kano_
  property_count: 0
  slug: craft-io-omit-item.workspaceid-or-initiativeid-or-sprint-or-quarter-or-assignee-or-storypoints-or-estimatedhours-or-objective-or-keyresult-or-persona-or-personas-or-parent-or-labels-or-kano-
- name: OptionShape
  property_count: 0
  slug: craft-io-optionshape
- name: OutIn
  property_count: 2
  slug: craft-io-outin
- name: PaginationMetadata
  property_count: 4
  slug: craft-io-paginationmetadata
- name: Person
  property_count: 3
  slug: craft-io-person
- name: Persona
  property_count: 3
  slug: craft-io-persona
- name: Pick_Item.Exclude_keyofItem.workspaceId-or-initiativeId-or-sprint-or-quarter-or-assignee-or-storyPoints-or-estimatedHours-or-objective-or-keyResult-or-persona-or-personas-or-parent-or-labels-or-kano__
  property_count: 23
  slug: craft-io-pick-item.exclude-keyofitem.workspaceid-or-initiativeid-or-sprint-or-quarter-or-assignee-or-storypoints-or-estimatedhours-or-objective-or-keyresult-or-persona-or-personas-or-parent-or-labels-or-kano--
- name: PlainIdeaRequest
  property_count: 7
  slug: craft-io-plainidearequest
- name: PortalForm
  property_count: 4
  slug: craft-io-portalform
- name: PortalImportance
  property_count: 3
  slug: craft-io-portalimportance
- name: Portfolio
  property_count: 4
  slug: craft-io-portfolio
- name: SlackConnection
  property_count: 5
  slug: craft-io-slackconnection
- name: SlackPortal
  property_count: 4
  slug: craft-io-slackportal
- name: SlackTeamInfo
  property_count: 0
  slug: craft-io-slackteaminfo
- name: TeamInfo
  property_count: 2
  slug: craft-io-teaminfo
- name: Terminology
  property_count: 4
  slug: craft-io-terminology
- name: ValidateErrorJSON
  property_count: 2
  slug: craft-io-validateerrorjson
- name: Workspace
  property_count: 4
  slug: craft-io-workspace
jsonld:
- class_count: 42
  name: Craft Io Context
  property_count: 4
  slug: craft-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.craft.io over HTTP.
  name: Craft.io MCP Server
  slug: craft-io
modified: '2026-06-13'
name: Craft.io
nav: Providers
network: true
overview: 'Craft.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Workspace API, Portfolio API, Feedback Portal API, and 7 more. Tagged areas include Product Management, Roadmaps, OKRs, Backlog, and Feedback.


  The Craft.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Craft.io''s developer surface includes authentication, documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Craft.io Plans Pricing
  plan_count: 3
  slug: craft-io-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Craft.io Rate Limits
  slug: craft-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Craft.io — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: craft-io-jsonschema-spectral-rules
score:
  band: thin
  composite: 37.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 37.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.18
  coverage:
    artifact_dirs: 22
    catalog_earned: 51.3
    catalog_earned_first_party: 0.0
    catalog_gap: 63.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 72.9
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 37.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/craft-io/craft-io-2026-06-20T175212.png
security:
- kind: authentication
  name: Craft.io Authentication
  slug: craft-io-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Craft.io Domain Security
  slug: craft-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: craft-io
tags:
- Product Management
- Roadmaps
- OKRs
- Backlog
- Feedback
- Portfolio
- Specification
website: https://craft.io/
---
