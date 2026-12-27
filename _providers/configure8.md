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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 40.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 60
  human_in_the_loop: 0
  name: Configure8 Agentic Access
  operation_count: 89
  slug: configure8-agentic-access
  summary_line: 89 operations · 60 acting
api_count: 1
apis:
- baseURL: https://app.configure8.io/public/v1
  baseurl_source: declared
  description: The Catalog Entities API from Configure8 — 7 operation(s) for catalog entities.
  name: Configure8 Catalog Entities API
  phrasing_intents:
  - id: queryCatalogEntities
    intent: Search catalog entities
    question: Which catalog entities are owned by a given owner?
  - id: getCatalogEntity
    intent: Get a catalog entity
    question: How do I look up one catalog entity by its ID?
  - id: updateCatalogEntity
    intent: Update a catalog entity
    question: How do I change the description of an existing catalog entity?
  - id: deleteCatalogEntity
    intent: Delete a catalog entity
    question: How do I remove a catalog entity?
  - id: createServiceEntity
    intent: Create a service catalog entity
    question: How do I add a new service to the catalog?
  - id: createResourceEntity
    intent: Create a resource catalog entity
    question: How do I catalog a new resource?
  - id: createPersonEntity
    intent: Create a person catalog entity
    question: How do I add a person to the catalog?
  - id: createSystemEntity
    intent: Create a system catalog entity
    question: How do I catalog a new system?
  phrasing_ops: 9
  slug: configure8-catalog-entities-api
- baseURL: https://app.configure8.io/public/v1
  baseurl_source: declared
  description: The Catalog Relations API from Configure8 — 2 operation(s) for catalog relations.
  name: Configure8 Catalog Relations API
  phrasing_intents:
  - id: listCatalogRelations
    intent: List relations between catalog entities
    question: What relations exist between two catalog entities?
  - id: createCatalogRelation
    intent: Create a relation between two catalog entities
    question: How do I link two catalog entities together?
  - id: deleteCatalogRelation
    intent: Delete a catalog relation
    question: How do I remove a relation between two catalog entities?
  phrasing_ops: 3
  slug: configure8-catalog-relations-api
- baseURL: https://app.configure8.io/public/v1
  baseurl_source: declared
  description: The Deployments API from Configure8 — 1 operation(s) for deployments.
  name: Configure8 Deployments API
  phrasing_intents:
  - id: recordDeployment
    intent: Record a deployment
    question: How do I log a new deployment of a service?
  phrasing_ops: 1
  slug: configure8-deployments-api
- baseURL: https://app.configure8.io/public/v1
  baseurl_source: declared
  description: The Scorecards API from Configure8 — 2 operation(s) for scorecards.
  name: Configure8 Scorecards API
  phrasing_intents:
  - id: listScorecards
    intent: List scorecards
    question: Which scorecards are available to me?
  - id: getScorecard
    intent: Get a scorecard
    question: How do I view one scorecard by id?
  phrasing_ops: 2
  slug: configure8-scorecards-api
- baseURL: https://app.configure8.io/public/v1
  baseurl_source: declared
  description: The Users API from Configure8 — 2 operation(s) for users.
  name: Configure8 Users API
  phrasing_intents:
  - id: listUsers
    intent: List users by email or role
    question: Which users have a given email address?
  - id: updateUser
    intent: Update a user's name and email
    question: How do I change a user's name and email address?
  - id: deleteUser
    intent: Delete a user (legacy endpoint)
    question: How do I delete a user through the legacy users endpoint?
  - id: UserController_updateUserById
    intent: Update a user via the public v1 endpoint
    question: How do I change a user's display name through the public v1 path?
  - id: UserController_deleteUserById
    intent: Delete a user via the public v1 endpoint
    question: Can I delete a user through the public v1 users path?
  - id: UserController_getAllUsers
    intent: Search users by keyword
    question: How do I search users by name or email?
  phrasing_ops: 6
  slug: configure8-users-api
- baseURL: https://app.configure8.io/public/v1
  baseurl_source: declared
  description: The Catalog Entity API from Configure8 — 22 operation(s) for catalog entity.
  name: Configure8 Catalog Entity API
  phrasing_intents:
  - id: CatalogEntityController_getCatalogEntities
    intent: Search catalog entities
    question: How do I find catalog entities whose name matches a term?
  - id: CatalogEntityController_getCatalogEntityById
    intent: Get a catalog entity
    question: How do I look up one catalog entity by its ID?
  - id: CatalogEntityController_deleteCatalogEntityById
    intent: Delete a catalog entity
    question: How do I delete a catalog entity?
  - id: CatalogEntityController_createPersonEntity
    intent: Create a person catalog entity
    question: How do I add a person to the catalog?
  - id: CatalogEntityController_updateResourceEntity
    intent: Update a resource catalog entity
    question: How do I update a resource catalog entity?
  - id: CatalogEntityController_updateServiceEntity
    intent: Update a service catalog entity
    question: How do I update a service catalog entity?
  - id: CatalogEntityController_updatePersonEntity
    intent: Update a person catalog entity
    question: How do I update a person catalog entity?
  - id: CatalogEntityController_createCatalogResourceEntity
    intent: Create a resource catalog entity
    question: How do I add a resource to the catalog?
  phrasing_ops: 23
  slug: configure8-catalog-entity-api
- baseURL: https://app.configure8.io/public/v1
  baseurl_source: declared
  description: The Catalog Entity Batch API from Configure8 — 2 operation(s) for catalog entity batch.
  name: Configure8 Catalog Entity Batch API
  phrasing_intents:
  - id: CatalogEntityBatchController_createCatalogEntitiesBulk
    intent: Create catalog entities in bulk
    question: How do I add many new resource catalog entities at once?
  - id: CatalogEntityBatchController_deleteCatalogEntitiesBulk
    intent: Delete catalog entities in bulk
    question: Can I remove several catalog entities in one request?
  phrasing_ops: 2
  slug: configure8-catalog-entity-batch-api
- baseURL: https://app.configure8.io/public/v1
  baseurl_source: declared
  description: The Catalog Entity Metadata API from Configure8 — 1 operation(s) for catalog entity metadata.
  name: Configure8 Catalog Entity Metadata API
  phrasing_intents:
  - id: CatalogEntityMetadataController_getCatalogEntityMetadataById
    intent: Get a catalog entity's metadata
    question: What metadata is stored on a catalog entity?
  - id: CatalogEntityMetadataController_updateCatalogEntityMetadataById
    intent: Update a catalog entity's metadata
    question: How do I add or change metadata on a catalog entity?
  phrasing_ops: 2
  slug: configure8-catalog-entity-metadata-api
- baseURL: https://app.configure8.io/public/v1
  baseurl_source: declared
  description: The Catalog Relation API from Configure8 — 1 operation(s) for catalog relation.
  name: Configure8 Catalog Relation API
  phrasing_intents:
  - id: CatalogRelationController_getCatalogEntityRelations
    intent: List catalog entity relations
    question: Which catalog entities point to a given target entity?
  - id: CatalogRelationController_createCatalogEntityRelation
    intent: Create a relation between catalog entities
    question: How do I link two catalog entities together?
  - id: CatalogRelationController_deleteCatalogRelationById
    intent: Delete a catalog entity relation
    question: How do I remove a relation between two catalog entities?
  phrasing_ops: 3
  slug: configure8-catalog-relation-api
- baseURL: https://app.configure8.io/public/v1
  baseurl_source: declared
  description: The Credential API from Configure8 — 2 operation(s) for credential.
  name: Configure8 Credential API
  phrasing_intents:
  - id: CredentialController_getCredentials
    intent: List stored credentials
    question: Which credentials are stored in Configure8?
  - id: CredentialController_createCredential
    intent: Store a new credential
    question: How do I store a new credential for a provider?
  - id: CredentialController_updateCredential
    intent: Update a stored credential
    question: Can I change the configuration of an existing credential?
  - id: CredentialController_deleteCredential
    intent: Delete a stored credential
    question: How do I remove a credential I no longer use?
  phrasing_ops: 4
  slug: configure8-credential-api
- baseURL: https://app.configure8.io/public/v1
  baseurl_source: declared
  description: The Deployment API from Configure8 — 2 operation(s) for deployment.
  name: Configure8 Deployment API
  phrasing_intents:
  - id: DeploymentController_create
    intent: Create a deployment
    question: How do I record a new deployment to a repository?
  - id: DeploymentController_getDeployments
    intent: List deployments
    question: Which deployments exist in my organization?
  - id: DeploymentController_update
    intent: Update a deployment
    question: Can I change the status of an existing deployment?
  - id: DeploymentController_delete
    intent: Delete a deployment
    question: Can I remove a deployment I no longer need?
  phrasing_ops: 4
  slug: configure8-deployment-api
- baseURL: https://app.configure8.io/public/v1
  baseurl_source: declared
  description: The Module Settings API from Configure8 — 2 operation(s) for module settings.
  name: Configure8 Module Settings API
  phrasing_intents:
  - id: ModuleSettingsController_getModuleSettingById
    intent: Get a module setting
    question: How do I read one module setting by its id?
  - id: ModuleSettingsController_createModuleSetting
    intent: Create a module setting
    question: How do I add a new module setting for a service?
  phrasing_ops: 2
  slug: configure8-module-settings-api
- baseURL: https://app.configure8.io/public/v1
  baseurl_source: declared
  description: The Private SCIM API from Configure8 — 1 operation(s) for private scim.
  name: Configure8 Private SCIM API
  phrasing_intents:
  - id: ScimController_updateScimConfig
    intent: Update the SCIM config status
    question: Can I change the status of the SCIM config?
  - id: ScimController_deleteScimConfig
    intent: Delete the SCIM config
    question: How do I turn off SCIM provisioning for my organization?
  - id: ScimController_getScimConfig
    intent: Get the SCIM provisioning config
    question: Is SCIM configured for my organization?
  phrasing_ops: 3
  slug: configure8-private-scim-api
- baseURL: https://app.configure8.io/public/v1
  baseurl_source: declared
  description: The SCIM API from Configure8 — 8 operation(s) for scim.
  name: Configure8 SCIM API
  phrasing_intents:
  - id: SCIMController_getUser
    intent: Get a SCIM user
    question: How do I read one user's details from the SCIM endpoint?
  - id: SCIMController_putUser
    intent: Replace a SCIM user
    question: How do I overwrite a user's profile in SCIM?
  - id: SCIMController_patchUser
    intent: Patch a SCIM user
    question: How do I deactivate a user without resending the full profile?
  - id: SCIMController_deleteUser
    intent: Delete a SCIM user
    question: How do I remove a user from SCIM?
  - id: SCIMController_getUsers
    intent: List SCIM users
    question: Which users exist in the SCIM directory?
  - id: SCIMController_createUser
    intent: Create a SCIM user
    question: How do I provision a new user in SCIM?
  - id: SCIMController_getGroups
    intent: List SCIM groups
    question: What groups exist in the SCIM directory?
  - id: SCIMController_createGroup
    intent: Create a SCIM group
    question: How do I create a group in SCIM?
  phrasing_ops: 16
  slug: configure8-scim-api
- baseURL: https://app.configure8.io/public/v1
  baseurl_source: declared
  description: The Scorecard API from Configure8 — 5 operation(s) for scorecard.
  name: Configure8 Scorecard API
  phrasing_intents:
  - id: ScorecardController_createScorecardSchedule
    intent: Trigger a reevaluate of a scorecard
    question: How do I kick off a reevaluate of a scorecard definition?
  - id: ScorecardController_getScorecards
    intent: List scorecard definitions
    question: Which scorecard definitions exist in my organization?
  - id: ScorecardController_getMetricsByScorecardId
    intent: List the metrics of a scorecard
    question: What metrics make up a particular scorecard?
  - id: ScorecardController_getScorecardMetricResults
    intent: Get a scorecard's evaluation results
    question: What did a scorecard return when it ran?
  - id: ScorecardController_updateScorecardById
    intent: Update a scorecard definition
    question: How do I change the metrics or status of an existing scorecard?
  - id: ScorecardController_getScorecardDefinitionById
    intent: Get a scorecard definition
    question: What are the metrics and status of a specific scorecard?
  phrasing_ops: 6
  slug: configure8-scorecard-api
- baseURL: https://app.configure8.io/public/v1
  baseurl_source: declared
  description: The Sync API from Configure8 — 2 operation(s) for sync.
  name: Configure8 Sync API
  phrasing_intents:
  - id: SyncController_getServiceDiff
    intent: Get a diff of services and dependencies
    question: How do I compare my service definitions against the current configuration?
  - id: SyncController_applyServiceDiff
    intent: Apply a diff of services and dependencies
    question: How do I apply a batch of service changes and their dependencies?
  phrasing_ops: 2
  slug: configure8-sync-api
- baseURL: https://app.configure8.io/public/v1
  baseurl_source: declared
  description: The Templates API from Configure8 — 1 operation(s) for templates.
  name: Configure8 Templates API
  phrasing_intents:
  - id: TemplateController_getAllTemplates
    intent: List public templates
    question: What public templates are available for my entity type?
  phrasing_ops: 1
  slug: configure8-templates-api
artifact_total: 39
asyncapis:
- description: ''
  name: Configure8 Self Service Actions Webhooks
  slug: configure8-self-service-actions-webhooks
collections:
- collection_type: open
  name: Configure8 Public REST Catalog Entities API
  slug: open-configure8-catalog-entities-api
- collection_type: open
  name: Configure8 Public REST Catalog Entities Catalog Relations API
  slug: open-configure8-catalog-relations-api
- collection_type: open
  name: Configure8 Public REST Catalog Entities Deployments API
  slug: open-configure8-deployments-api
- collection_type: open
  name: Configure8 Public REST Catalog Entities Scorecards API
  slug: open-configure8-scorecards-api
- collection_type: open
  name: Configure8 Public REST Catalog Entities Users API
  slug: open-configure8-users-api
- collection_type: open
  name: Configure8 Public REST API
  slug: open-configure8
common:
- group: commercial
  href: https://artifacts.apis.io/configure8/finops/configure8-finops.yml
  title: ''
  type: FinOps
  url: finops/configure8-finops.yml
- group: other
  href: https://artifacts.apis.io/configure8/overlays/configure8-c8-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/configure8-c8-public-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/configure8/agentic-access/configure8-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/configure8-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/configure8/security/configure8-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/configure8-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/configure8/security/configure8-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/configure8-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/configure8/security/configure8-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/configure8-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/configure8/security/configure8-trust-center.yml
  title: ''
  type: Compliance
  url: security/configure8-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/configure8/security/configure8-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/configure8-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/configure8/authentication/configure8-authentication.yml
  title: ''
  type: Authentication
  url: authentication/configure8-authentication.yml
- group: design
  href: https://artifacts.apis.io/configure8/conventions/configure8-conventions.yml
  title: ''
  type: Conventions
  url: conventions/configure8-conventions.yml
- group: design
  href: https://artifacts.apis.io/configure8/conformance/configure8-conformance.yml
  title: ''
  type: Conformance
  url: conformance/configure8-conformance.yml
- group: design
  href: https://artifacts.apis.io/configure8/errors/configure8-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/configure8-problem-types.yml
- group: design
  href: https://artifacts.apis.io/configure8/lifecycle/configure8-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/configure8-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/configure8/data-model/configure8-data-model.yml
  title: ''
  type: DataModel
  url: data-model/configure8-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/configure8/plans/configure8-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/configure8-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/configure8/rate-limits/configure8-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/configure8-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/configure8/well-known/configure8-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/configure8-well-known.yml
- group: agent
  href: https://artifacts.apis.io/configure8/llms/configure8-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/configure8-llms.txt
- group: agent
  href: https://artifacts.apis.io/configure8/mcp/configure8-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/configure8-mcp.yml
- group: agent
  href: https://artifacts.apis.io/configure8/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/configure8/asyncapi/configure8-self-service-actions-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/configure8-self-service-actions-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/configure8/changelog/configure8-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/configure8-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://configure8.io/docs-sub/configure8-product-docs/extras/release-notes
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Configure8inc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/configure8
- group: company
  title: ''
  type: Website
  url: https://www.configure8.io/
- group: docs
  title: ''
  type: Documentation
  url: https://configure8.io/docs-sub/configure8-product-docs
- group: docs
  title: ''
  type: APIReference
  url: https://configure8.readme.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://configure8.io/docs-sub/configure8-product-docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.configure8.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.configure8.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://configure8.io/try-now
- group: operate
  title: ''
  type: Support
  url: https://configure8.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://configure8.io/tos.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://configure8.io/privacy/policy
- group: other
  title: ''
  type: Platform Engineering
  url: https://platformengineering.org/tools/configur8
- group: commercial
  href: https://artifacts.apis.io/configure8/terms/configure8-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/configure8-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/configure8/privacy/configure8-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/configure8-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/configure8/eligibility/configure8-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/configure8-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/configure8/ai-preferences/configure8-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/configure8-ai-preferences.yml
created: '2026-03-16'
description: Configure8 is a commercial Internal Developer Portal (IDP) that gives engineering organizations a unified catalog of services, environments, and resources, with dependency mapping across cloud and on-premises infrastructure. It pairs that catalog with scorecards for software health and golden-path compliance, no-code self-service actions for developers, and FinOps-style cloud cost visibility. Configure8 supports SaaS and self-hosted deployments and ships with enterprise features such as RBAC, SCIM, SSO, audit logging, and a public REST API.
finops:
- has_sources: true
  method: derived
  name: Configure8 Finops
  primary_unit: user
  service_category: ''
  slug: configure8-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/configure8.png
layout: provider
mcp_servers:
- description: 'configure8''s ReadMe-hosted API reference exposes a Model Context Protocol endpoint at https://configure8.readme.io/mcp. A POST of {"jsonrpc":"2.0","id":1,"method":"tools/list"} with Accept: applicatio'
  name: configure8 documentation MCP server
  slug: configure8-documentation-mcp-server
modified: '2026-09-05'
name: Configure8
nav: Providers
network: true
overview: 'Configure8 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Catalog Entities API, Catalog Relations API, Deployments API, and 14 more. Tagged areas include Catalog, Cloud Cost, Developer Experience, DevOps, and Internal Developer Portal.


  The Configure8 catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Configure8''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, engineering blog, pricing, and 33 more developer resources.'
plans:
- name: Configure8 Plans Pricing
  plan_count: 5
  slug: configure8-plans-pricing
- name: Configure8 Price Estimates
  plan_count: 0
  slug: configure8-price-estimates
random_paper: 18
rate_limits:
- limit_count: 0
  name: Configure8 Rate Limits
  slug: configure8-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Configure8 API Rules
  rule_count: 53
  severity_counts:
    error: 45
    hint: 0
    info: 3
    warn: 5
  slug: configure8-rules
score:
  band: strong
  composite: 58.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.73
      facet: regulatory
      mean: 15.1
      score: 33.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.21
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 43.4
    developer_ergonomics: 48.3
    discoverability: 85.0
    operational_transparency: 35.7
  previous_composite: 58.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 29.4
      derived: 5
      marker_coverage: 29.4
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/configure8/configure8-2026-06-20T174854.png
security:
- kind: authentication
  name: Configure8 Authentication
  slug: configure8-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Configure8 Domain Security
  slug: configure8-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Configure8 Vulnerability Disclosure
  slug: configure8-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Configure8 Trust Center
  slug: configure8-trust-center
  summary_line: SOC 2
skill_count: 4
skills:
- name: configure8-catalog-onboard-service
  slug: configure8-catalog-onboard-service
  url: https://artifacts.apis.io/configure8/skills/configure8-catalog-onboard-service.md
- name: configure8-record-deployment
  slug: configure8-record-deployment
  url: https://artifacts.apis.io/configure8/skills/configure8-record-deployment.md
- name: configure8-scorecard-run-and-read
  slug: configure8-scorecard-run-and-read
  url: https://artifacts.apis.io/configure8/skills/configure8-scorecard-run-and-read.md
- name: configure8-sync-services-safely
  slug: configure8-sync-services-safely
  url: https://artifacts.apis.io/configure8/skills/configure8-sync-services-safely.md
slug: configure8
tags:
- Catalog
- Cloud Cost
- Developer Experience
- DevOps
- Internal Developer Portal
- Platform Engineering
- Scorecards
- Self-Service
- Service Catalog
- SRE
- Developer Portal
website: https://www.configure8.io/
---
