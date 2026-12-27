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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    event_surface_described: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 293
  human_in_the_loop: 0
  name: Limble CMMS Agentic Access
  operation_count: 412
  slug: limble-cmms-agentic-access
  summary_line: 412 operations · 293 acting
api_count: 2
apis:
- description: 'The Limble CMMS REST API V2 provides HTTPS access to maintenance management data including assets, locations, work orders, preventive maintenance tasks, parts, purchase orders, users, vendors, teams, '
  name: Limble API V2
  slug: limble-api-v2
- baseURL: https://api.limblecmms.com
  baseurl_source: declared
  description: The Routes API from Limble CMMS — 120 operation(s) for routes.
  name: Limble CMMS Routes API
  phrasing_intents:
  - id: getMe
    intent: Check which customer and plan my API keys belong to
    question: Which Limble customer account are my API keys authenticated as?
  - id: putAssetsByAssetIDImage
    intent: Set the main image for an asset
    question: Can I upload a main photo for a piece of equipment?
  - id: deleteAssetsByAssetIDImage
    intent: Remove an asset's main image
    question: How can I take the main photo off an asset?
  - id: getAssetsFields
    intent: List custom field values on assets
    question: What values are stored in the Make, Model and other custom fields on my assets?
  - id: postAssetsFields
    intent: Create a new suggested field for assets
    question: Can I add a new custom field option that assets at a location can use?
  - id: getAssetsFieldsSuggested
    intent: List suggested fields available to assets
    question: Which fields can an asset choose from when setting up its fields?
  - id: getAssetsFieldsHistory
    intent: Get the change history of asset field values
    question: How have an asset's field values changed over time?
  - id: putAssetsByAssetIDFields
    intent: Attach a suggested field to an asset
    question: How do I add the Make field to an asset that doesn't have it yet?
  phrasing_ops: 212
  slug: limble-cmms-routes-api
- description: 'Official hosted Model Context Protocol server at https://mcp.limblecmms.com/mcp (Streamable HTTP) that exposes Limble CMMS data and actions to MCP clients (Cursor, Claude Desktop, Claude Code, GitHub '
  name: Limble MCP Server
  slug: limble-mcp-server
artifact_total: 92
asyncapis:
- description: ''
  name: Limble Cmms Webhooks
  slug: limble-cmms-webhooks
collections:
- collection_type: open
  name: Limble API V2 Assets API
  slug: open-limble-cmms-assets-api
- collection_type: open
  name: Limble API V2 Assets Batch API
  slug: open-limble-cmms-batch-api
- collection_type: open
  name: Limble API V2 Assets Bills API
  slug: open-limble-cmms-bills-api
- collection_type: open
  name: Limble API V2 Assets Budgets API
  slug: open-limble-cmms-budgets-api
- collection_type: open
  name: Limble API V2 Assets Capacity API
  slug: open-limble-cmms-capacity-api
- collection_type: open
  name: Limble API V2 Assets Categories API
  slug: open-limble-cmms-categories-api
- collection_type: open
  name: Limble API V2 Assets Comments API
  slug: open-limble-cmms-comments-api
- collection_type: open
  name: Limble API V2 Assets Exceptions API
  slug: open-limble-cmms-exceptions-api
- collection_type: open
  name: Limble API V2 Assets Fields API
  slug: open-limble-cmms-fields-api
- collection_type: open
  name: Limble API V2 Assets Files API
  slug: open-limble-cmms-files-api
- collection_type: open
  name: Limble API V2 Assets General Ledgers API
  slug: open-limble-cmms-general-ledgers-api
- collection_type: open
  name: Limble API V2 Assets Image API
  slug: open-limble-cmms-image-api
- collection_type: open
  name: Limble API V2 Assets Images API
  slug: open-limble-cmms-images-api
- collection_type: open
  name: Limble API V2 Assets Instructions API
  slug: open-limble-cmms-instructions-api
- collection_type: open
  name: Limble API V2 Assets Invoices API
  slug: open-limble-cmms-invoices-api
- collection_type: open
  name: Limble API V2 Assets Items API
  slug: open-limble-cmms-items-api
- collection_type: open
  name: Limble API V2 Assets Labor API
  slug: open-limble-cmms-labor-api
- collection_type: open
  name: Limble API V2 Assets Locations API
  slug: open-limble-cmms-locations-api
- collection_type: open
  name: Limble API V2 Assets Logs API
  slug: open-limble-cmms-logs-api
- collection_type: open
  name: Limble API V2 Assets Me API
  slug: open-limble-cmms-me-api
- collection_type: open
  name: Limble API V2 Assets Options API
  slug: open-limble-cmms-options-api
- collection_type: open
  name: Limble API V2 Assets Parts API
  slug: open-limble-cmms-parts-api
- collection_type: open
  name: Limble API V2 Assets Priorities API
  slug: open-limble-cmms-priorities-api
- collection_type: open
  name: Limble API V2 Assets Purchasables API
  slug: open-limble-cmms-purchasables-api
- collection_type: open
  name: Limble API V2 Assets Purchase Orders API
  slug: open-limble-cmms-purchase-orders-api
- collection_type: open
  name: Limble API V2 Assets Regions API
  slug: open-limble-cmms-regions-api
- collection_type: open
  name: Limble API V2 Assets Roles API
  slug: open-limble-cmms-roles-api
- collection_type: open
  name: Limble API V2 Assets Routes API
  slug: open-limble-cmms-routes-api
- collection_type: open
  name: Limble API V2 Assets Schedules API
  slug: open-limble-cmms-schedules-api
- collection_type: open
  name: Limble API V2 Assets State API
  slug: open-limble-cmms-state-api
- collection_type: open
  name: Limble API V2 Assets Statuses API
  slug: open-limble-cmms-statuses-api
- collection_type: open
  name: Limble API V2 Assets Steps API
  slug: open-limble-cmms-steps-api
- collection_type: open
  name: Limble API V2 Assets Tags API
  slug: open-limble-cmms-tags-api
- collection_type: open
  name: Limble API V2 Assets Tasks API
  slug: open-limble-cmms-tasks-api
- collection_type: open
  name: Limble API V2 Assets Teams API
  slug: open-limble-cmms-teams-api
- collection_type: open
  name: Limble API V2 Assets Transactions API
  slug: open-limble-cmms-transactions-api
- collection_type: open
  name: Limble API V2 Assets Units of Measure API
  slug: open-limble-cmms-units-of-measure-api
- collection_type: open
  name: Limble API V2 Assets Users API
  slug: open-limble-cmms-users-api
- collection_type: open
  name: Limble API V2 Assets Vendor Associations API
  slug: open-limble-cmms-vendor-associations-api
- collection_type: open
  name: Limble API V2 Assets Vendors API
  slug: open-limble-cmms-vendors-api
- collection_type: open
  name: Limble API V2 Assets Webhooks API
  slug: open-limble-cmms-webhooks-api
- collection_type: open
  name: Limble API V2 Assets Work Request Submissions API
  slug: open-limble-cmms-work-request-submissions-api
common:
- group: other
  href: https://artifacts.apis.io/limble-cmms/capabilities/limble-cmms-capability-edges.yml
  title: Limble CMMS Business Capability Map
  type: CapabilityMap
  url: capabilities/limble-cmms-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.limblecmms.com/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.limblecmms.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.limblecmms.com/en/articles/11932574-managing-api-keys-in-limble
- group: operate
  title: ''
  type: Support
  url: https://help.limblecmms.com/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.limblecmms.com/en/
- group: operate
  title: ''
  type: Community
  url: https://community.limble.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LimbleCMMS
- group: start
  title: ''
  type: SignUp
  url: https://limble.com/demo-request
- group: start
  title: ''
  type: Login
  url: https://auth.limblecmms.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://limble.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://limble.com/privacy
- group: other
  title: ''
  type: DataProcessingAddendum
  url: https://limble.com/data-processing-addendum
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/5190375/SVfRsT5S
- group: operate
  title: ''
  type: StatusPage
  url: https://status.limblecmms.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://limble.com/releases
- group: agent
  href: https://artifacts.apis.io/limble-cmms/mcp/limble-cmms-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/limble-cmms-mcp.yml
- group: build
  href: https://artifacts.apis.io/limble-cmms/mcp/limble-cmms-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/limble-cmms-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/limble-cmms/llms/limble-cmms-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/limble-cmms-llms.txt
- group: design
  href: https://artifacts.apis.io/limble-cmms/conventions/limble-cmms-conventions.yml
  title: ''
  type: Conventions
  url: conventions/limble-cmms-conventions.yml
- group: design
  href: https://artifacts.apis.io/limble-cmms/lifecycle/limble-cmms-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/limble-cmms-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/limble-cmms/conformance/limble-cmms-conformance.yml
  title: ''
  type: Conformance
  url: conformance/limble-cmms-conformance.yml
- group: auth
  href: https://artifacts.apis.io/limble-cmms/security/limble-cmms-trust-center.yml
  title: ''
  type: Compliance
  url: security/limble-cmms-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/limble-cmms/security/limble-cmms-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/limble-cmms-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/limble-cmms/security/limble-cmms-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/limble-cmms-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/limble-cmms/errors/limble-cmms-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/limble-cmms-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/limble-cmms/rate-limits/limble-cmms-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/limble-cmms-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/limble-cmms/plans/limble-cmms-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/limble-cmms-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/limble-cmms/changelog/limble-cmms-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/limble-cmms-changelog.yml
- group: build
  href: https://artifacts.apis.io/limble-cmms/packages/limble-cmms-packages.yml
  title: ''
  type: Packages
  url: packages/limble-cmms-packages.yml
- group: design
  href: https://artifacts.apis.io/limble-cmms/asyncapi/limble-cmms-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/limble-cmms-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/limble-cmms/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/limble-cmms/data-model/limble-cmms-data-model.yml
  title: ''
  type: DataModel
  url: data-model/limble-cmms-data-model.yml
- group: other
  href: https://artifacts.apis.io/limble-cmms/overlays/limble-cmms-limble-api-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/limble-cmms-limble-api-v2-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/limble-cmms/agentic-access/limble-cmms-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/limble-cmms-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/limble-cmms/security/limble-cmms-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/limble-cmms-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/limble-cmms/security/limble-cmms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/limble-cmms-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/limble-cmms/authentication/limble-cmms-authentication.yml
  title: ''
  type: Authentication
  url: authentication/limble-cmms-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://limble.com
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.limblecmms.com/
- group: start
  title: ''
  type: Portal
  url: https://help.limblecmms.com/en/collections/3322827-api
- group: company
  title: ''
  type: Blog
  url: https://limble.com/blog/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/limble-cmms
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@LimbleCMMS
- group: commercial
  title: ''
  type: Pricing
  url: https://limble.com/pricing/
- group: company
  title: ''
  type: About
  url: https://limble.com/company/
- group: build
  title: ''
  type: Integrations
  url: https://limble.com/integrations/
- group: start
  title: ''
  type: Signup
  url: https://limble.com/register/
- group: commercial
  href: https://artifacts.apis.io/limble-cmms/terms/limble-cmms-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/limble-cmms-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/limble-cmms/privacy/limble-cmms-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/limble-cmms-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/limble-cmms/eligibility/limble-cmms-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/limble-cmms-eligibility.yml
created: '2026-06-05'
description: Limble CMMS is a cloud-based computerized maintenance management system (CMMS) for manufacturing, facilities, and fleet maintenance teams. The Limble REST API V2 provides programmatic access to assets, locations, work orders, preventive maintenance schedules, parts inventory, purchase orders, vendors, users, and webhooks across regionally distributed endpoints covering North America, Canada, Australia, and Europe.
examples:
- key_count: 2
  name: Limble CMMS Create Asset Example
  slug: limble-cmms-create-asset-example
- key_count: 2
  name: Limble CMMS Create Part Example
  slug: limble-cmms-create-part-example
- key_count: 2
  name: Limble CMMS Create Task Example
  slug: limble-cmms-create-task-example
- key_count: 2
  name: Limble CMMS Create Webhook Example
  slug: limble-cmms-create-webhook-example
- key_count: 2
  name: Limble CMMS List Assets Example
  slug: limble-cmms-list-assets-example
- key_count: 2
  name: Limble CMMS List Parts Example
  slug: limble-cmms-list-parts-example
- key_count: 2
  name: Limble CMMS List Purchase Orders Example
  slug: limble-cmms-list-purchase-orders-example
- key_count: 2
  name: Limble CMMS List Tasks Example
  slug: limble-cmms-list-tasks-example
- key_count: 2
  name: Limble CMMS List Vendors Example
  slug: limble-cmms-list-vendors-example
finops:
- has_sources: true
  method: derived
  name: Limble CMMS Finops
  primary_unit: ''
  service_category: ''
  slug: limble-cmms-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/limble-cmms.png
json_schemas:
- name: Asset
  property_count: 10
  slug: limble-cmms-asset
- name: Budget
  property_count: 12
  slug: limble-cmms-budget
- name: Location
  property_count: 14
  slug: limble-cmms-location
- name: Part
  property_count: 21
  slug: limble-cmms-part
- name: PmOccurrence
  property_count: 9
  slug: limble-cmms-pm-occurrence
- name: PmSchedule
  property_count: 8
  slug: limble-cmms-pm-schedule
- name: PmScheduleUpdateInput
  property_count: 7
  slug: limble-cmms-pm-schedule-update-input
- name: PmTemplate
  property_count: 8
  slug: limble-cmms-pm-template
- name: PurchaseOrder
  property_count: 27
  slug: limble-cmms-purchase-order
- name: Task
  property_count: 40
  slug: limble-cmms-task
- name: User
  property_count: 14
  slug: limble-cmms-user
- name: Vendor
  property_count: 11
  slug: limble-cmms-vendor
- name: WorkRequestSubmission
  property_count: 21
  slug: limble-cmms-work-request-submission
json_structures:
- name: Limble CMMS Asset Structure
  property_count: 0
  slug: limble-cmms-asset-structure
- name: Limble CMMS Location Structure
  property_count: 0
  slug: limble-cmms-location-structure
- name: Limble CMMS Part Structure
  property_count: 0
  slug: limble-cmms-part-structure
- name: Limble CMMS Purchase Order Structure
  property_count: 0
  slug: limble-cmms-purchase-order-structure
- name: Limble CMMS Task Structure
  property_count: 0
  slug: limble-cmms-task-structure
- name: Limble CMMS User Structure
  property_count: 0
  slug: limble-cmms-user-structure
- name: Limble CMMS Vendor Structure
  property_count: 0
  slug: limble-cmms-vendor-structure
- name: Limble CMMS Work Request Submission Structure
  property_count: 0
  slug: limble-cmms-work-request-submission-structure
jsonld:
- class_count: 17
  name: Limble Cmms Context
  property_count: 50
  slug: limble-cmms-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.limblecmms.com over HTTP.
  name: Limble CMMS MCP Server
  slug: limble-cmms
modified: '2026-06-05'
name: Limble CMMS
nav: Providers
network: true
overview: 'Limble CMMS publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Limble API V2, Routes API, and 1 more. Tagged areas include CMMS, Maintenance Management, Asset Management, Manufacturing, and Facility Management.


  The Limble CMMS catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Limble CMMS''s developer surface includes API reference, getting-started guide, support, signup flow, changelog, authentication, documentation, and 44 more developer resources.'
plans:
- name: Limble CMMS Plans Pricing
  plan_count: 3
  slug: limble-cmms-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 6
  name: Limble CMMS Rate Limits
  slug: limble-cmms-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Limble CMMS — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: limble-cmms-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 7
  extends: []
  name: Limble CMMS API Rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 2
    warn: 4
  slug: limble-cmms-rules
score:
  band: exemplar
  composite: 74.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.15
      facet: regulatory
      mean: 15.1
      score: 36.1
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 68.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.92
  coverage:
    artifact_dirs: 45
    catalog_earned: 75.3
    catalog_earned_first_party: 24.0
    catalog_gap: 39.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 85.1
    contract_governance: 14.4
    contract_quality: 74.7
    developer_ergonomics: 62.2
    discoverability: 85.0
    operational_transparency: 78.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 74.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 50.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: eu-ai-act
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/limble-cmms/limble-cmms-2026-06-20T184528.png
security:
- kind: authentication
  name: Limble CMMS Authentication
  slug: limble-cmms-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Limble CMMS Domain Security
  slug: limble-cmms-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Limble CMMS Vulnerability Disclosure
  slug: limble-cmms-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Limble CMMS Trust Center
  slug: limble-cmms-trust-center
  summary_line: SOC 2, GDPR
skill_count: 4
skills:
- name: limble-cmms-asset-registry
  slug: limble-cmms-asset-registry
  url: https://artifacts.apis.io/limble-cmms/skills/limble-cmms-asset-registry.md
- name: limble-cmms-purchase-order-flow
  slug: limble-cmms-purchase-order-flow
  url: https://artifacts.apis.io/limble-cmms/skills/limble-cmms-purchase-order-flow.md
- name: limble-cmms-work-order-lifecycle
  slug: limble-cmms-work-order-lifecycle
  url: https://artifacts.apis.io/limble-cmms/skills/limble-cmms-work-order-lifecycle.md
- name: limble-cmms-work-request-intake
  slug: limble-cmms-work-request-intake
  url: https://artifacts.apis.io/limble-cmms/skills/limble-cmms-work-request-intake.md
slug: limble-cmms
tags:
- CMMS
- Maintenance Management
- Asset Management
- Manufacturing
- Facility Management
- Work Orders
website: https://limble.com
---
