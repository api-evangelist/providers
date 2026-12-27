---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 39.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 0
  name: SwaggerHub Agentic Access
  operation_count: 59
  slug: swaggerhub-agentic-access
  summary_line: 59 operations · 37 acting
api_count: 3
apis:
- baseURL: https://api.swaggerhub.com
  baseurl_source: declared
  description: Manage shared component domains
  name: SwaggerHub Domains API
  phrasing_intents:
  - id: searchDomains
    intent: Search all API domains
    question: Which API domains are defined across the registry?
  - id: getOwnerDomains
    intent: List domains for an owner
    question: What domains does a particular user own?
  - id: getDomainVersions
    intent: List versions of a domain
    question: Which versions exist for a given domain?
  - id: saveDomainDefinition
    intent: Create or update a domain
    question: How do I create a new API domain?
  - id: deleteDomain
    intent: Delete a domain
    question: How do I delete an entire domain?
  - id: getDomainNotifications
    intent: Check notification status for a domain
    question: Who is notified when a domain is published?
  - id: setDomainNotifications
    intent: Turn on notifications for a domain
    question: How do I start getting notifications for a domain?
  - id: disableDomainNotifications
    intent: Stop notifications for a domain
    question: How do I stop getting notifications for a domain?
  phrasing_ops: 31
  slug: swaggerhub-domains-api
- baseURL: https://api.swaggerhub.com
  baseurl_source: declared
  description: Configure and trigger CI/CD integrations
  name: SwaggerHub Integrations API
  phrasing_intents:
  - id: getIntegrations
    intent: List an API's integrations
    question: Which integrations are attached to my API version?
  - id: createIntegration
    intent: Attach an integration to an API
    question: How do I attach a new integration to my API?
  - id: getIntegrationById
    intent: Get one API integration
    question: How do I look up a single integration on my API?
  - id: updateIntegration
    intent: Replace an API integration
    question: How do I overwrite an existing integration on my API?
  - id: deleteIntegration
    intent: Delete an API integration
    question: How do I remove an integration from my API?
  - id: patchIntegration
    intent: Partially update an API integration
    question: Can I change just one field of an existing API integration?
  - id: executeIntegration
    intent: Run an API integration
    question: How do I trigger an integration on my API?
  - id: getApiSourceControlFileAssociation
    intent: Get an API's source control file association
    question: Which source control files are linked to my API version?
  phrasing_ops: 10
  slug: swaggerhub-integrations-api
- baseURL: https://api.swaggerhub.com
  baseurl_source: declared
  description: Manage organization membership and roles
  name: SwaggerHub Organizations API
  phrasing_intents:
  - id: getOrganizationMembers
    intent: List members of an organization
    question: Who are the members of my SwaggerHub organization?
  - id: addOrganizationMembers
    intent: Invite users to an organization
    question: How do I invite someone to my organization by email?
  - id: removeOrganizationMember
    intent: Remove a member from an organization
    question: How do I remove someone from my organization?
  - id: updateOrganizationMemberRole
    intent: Change a member's role in an organization
    question: How do I make a team member an owner?
  phrasing_ops: 4
  slug: swaggerhub-organizations-api
- baseURL: https://api.swaggerhub.com
  baseurl_source: declared
  description: Organize APIs and domains into projects
  name: SwaggerHub Projects API
  phrasing_intents:
  - id: getProjectV2
    intent: Get a project by owner and id
    question: How do I look up a single project by its owner and project id?
  - id: saveProjectV2
    intent: Update a project's APIs, domains and templates
    question: How do I add new APIs to an existing project?
  - id: deleteProjectV2
    intent: Delete a project
    question: How do I delete a project I no longer use?
  - id: addSpecToProjectV2
    intent: Add an API, domain or template to a project
    question: How do I add a new API to an existing project?
  - id: getProjectIntegrations
    intent: List integrations on a project
    question: Which GitHub integrations are configured on a project?
  - id: createProjectIntegration
    intent: Link a GitHub repository to a project
    question: How do I connect a GitHub repository to a project?
  - id: getProjectIntegration
    intent: Get one integration on a project
    question: What are the details of a specific GitHub integration on a project?
  - id: updateProjectIntegration
    intent: Replace a project integration's configuration
    question: How do I change the repository a project integration points to?
  phrasing_ops: 14
  slug: swaggerhub-projects-api
- baseURL: https://api.swaggerhub.com
  baseurl_source: declared
  conformant_ops: 1
  description: Search across APIs, domains, and templates
  name: SwaggerHub Search API
  phrasing_intents:
  - id: searchSpecs
    intent: Search APIs, domains and templates
    question: How do I find an API by name in the registry?
  phrasing_ops: 1
  slug: swaggerhub-search-api
- baseURL: https://api.swaggerhub.com
  baseurl_source: declared
  description: API lifecycle and visibility settings
  name: SwaggerHub Settings API
  phrasing_intents:
  - id: getLifecycleSettings
    intent: Check whether an API version is published
    question: Is this version of my API published?
  - id: updateLifecycleSettings
    intent: Publish or unpublish an API version
    question: How do I publish a new version of my API?
  phrasing_ops: 2
  slug: swaggerhub-settings-api
- baseURL: https://api.swaggerhub.com
  baseurl_source: declared
  description: Spectral ruleset management for API standardization
  name: SwaggerHub Standardization API
  phrasing_intents:
  - id: getSpectralRulesetBundle
    intent: Download a Spectral ruleset bundle
    question: How do I download the Spectral ruleset bundle for my organization?
  - id: uploadSpectralRulesetBundle
    intent: Upload a Spectral ruleset bundle
    question: How do I create or replace a Spectral ruleset with a ZIP bundle?
  phrasing_ops: 2
  slug: swaggerhub-standardization-api
- baseURL: https://api.swaggerhub.com
  baseurl_source: declared
  description: Manage team membership and access
  name: SwaggerHub Teams API
  phrasing_intents:
  - id: getOrganizationTeams
    intent: List teams in an organization
    question: Which teams exist in my organization?
  - id: createTeam
    intent: Create a team
    question: How do I create a new team in my organization?
  - id: getTeamMembers
    intent: List the members of a team
    question: Who are the members of a particular team?
  - id: addTeamMember
    intent: Add a user to a team
    question: How do I add an existing organization member to a team?
  - id: removeTeamMember
    intent: Remove a user from a team
    question: How do I take a user off a team?
  phrasing_ops: 5
  slug: swaggerhub-teams-api
- baseURL: https://api.swaggerhub.com
  baseurl_source: declared
  description: Manage SwaggerHub API definitions and versions
  name: SwaggerHub APIs API
  phrasing_intents:
  - id: getApiCapabilities
    intent: Check my capabilities on an API
    question: What am I allowed to do on a particular API version?
  - id: getLifecycleSettings
    intent: Get an API's lifecycle settings
    question: What lifecycle settings are configured for my API?
  - id: setLifecycleSettings
    intent: Update an API's lifecycle settings
    question: How do I change the lifecycle settings of an API?
  - id: getPrivateSettings
    intent: Check an API's visibility settings
    question: Is my API private or public?
  - id: setPrivateSettings
    intent: Make an API private or public
    question: How do I make an API private?
  - id: searchApis
    intent: Search APIs
    question: Which APIs match a keyword?
  - id: getOwnerApis
    intent: List an owner's APIs
    question: What APIs does a particular owner have?
  - id: getApiVersions
    intent: List an API's versions
    question: What versions exist for an API?
  phrasing_ops: 42
  slug: swaggerhub-apis-api
- baseURL: https://api.swaggerhub.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Templates API from SwaggerHub — 14 operation(s) for templates.
  name: SwaggerHub Templates API
  phrasing_intents:
  - id: saveTemplateDefinition
    intent: Create or update a template
    question: How do I save a new template definition for my organization?
  - id: deleteTemplate
    intent: Delete a template
    question: How do I delete a template I no longer use?
  - id: getTemplateDefinition
    intent: Get a template's definition
    question: What does a specific template version contain?
  - id: deleteTemplateVersion
    intent: Delete one version of a template
    question: How do I remove a single outdated version of a template?
  - id: getTemplates
    intent: List templates
    question: Which templates does my organization have?
  - id: getTemplatePrivateSettings
    intent: Get a template's visibility settings
    question: Is a particular template version private?
  - id: setTemplatePrivateSettings
    intent: Set a template's visibility
    question: How do I make a template private?
  - id: forkTemplate
    intent: Fork a template
    question: How do I create a copy of a template to customize?
  phrasing_ops: 21
  slug: swaggerhub-templates-api
- baseURL: https://api.swaggerhub.com
  baseurl_source: declared
  description: The API References API from SwaggerHub, for api references.
  name: SwaggerHub API References API
  phrasing_intents:
  - id: createReference
    intent: Link source code to an OpenAPI spec
    question: How do I attach the source file a generated OpenAPI spec came from?
  phrasing_ops: 1
  slug: swaggerhub-api-references-api
- baseURL: https://api.swaggerhub.com
  baseurl_source: declared
  description: The Notifications API from SwaggerHub, for notifications.
  name: SwaggerHub Notifications API
  phrasing_intents:
  - id: disableNotifications
    intent: Turn off all my notifications
    question: How do I stop receiving all notifications at once?
  phrasing_ops: 1
  slug: swaggerhub-notifications-api
artifact_total: 69
asyncapis:
- description: ''
  name: Swaggerhub Webhooks
  slug: swaggerhub-webhooks
collections:
- collection_type: postman
  name: SwaggerHub Registry APIs API
  slug: postman-swaggerhub-apis-api
- collection_type: postman
  name: SwaggerHub Registry APIs Domains API
  slug: postman-swaggerhub-domains-api
- collection_type: postman
  name: SwaggerHub Registry APIs Integrations API
  slug: postman-swaggerhub-integrations-api
- collection_type: postman
  name: SwaggerHub Registry APIs Organizations API
  slug: postman-swaggerhub-organizations-api
- collection_type: postman
  name: SwaggerHub Registry APIs Projects API
  slug: postman-swaggerhub-projects-api
- collection_type: postman
  name: SwaggerHub Registry APIs Search API
  slug: postman-swaggerhub-search-api
- collection_type: postman
  name: SwaggerHub Registry APIs Settings API
  slug: postman-swaggerhub-settings-api
- collection_type: postman
  name: SwaggerHub Registry APIs Standardization API
  slug: postman-swaggerhub-standardization-api
- collection_type: postman
  name: SwaggerHub Registry APIs Teams API
  slug: postman-swaggerhub-teams-api
- collection_type: open
  name: SwaggerHub Registry APIs API
  slug: open-swaggerhub-apis-api
- collection_type: open
  name: SwaggerHub Registry APIs Domains API
  slug: open-swaggerhub-domains-api
- collection_type: open
  name: SwaggerHub Registry APIs Integrations API
  slug: open-swaggerhub-integrations-api
- collection_type: open
  name: SwaggerHub Registry APIs Organizations API
  slug: open-swaggerhub-organizations-api
- collection_type: open
  name: SwaggerHub Registry APIs Projects API
  slug: open-swaggerhub-projects-api
- collection_type: open
  name: SwaggerHub Registry API
  slug: open-swaggerhub-registry-api
- collection_type: open
  name: SwaggerHub Registry APIs Search API
  slug: open-swaggerhub-search-api
- collection_type: open
  name: SwaggerHub Registry APIs Settings API
  slug: open-swaggerhub-settings-api
- collection_type: open
  name: SwaggerHub Registry APIs Standardization API
  slug: open-swaggerhub-standardization-api
- collection_type: open
  name: SwaggerHub Registry APIs Teams API
  slug: open-swaggerhub-teams-api
- collection_type: open
  name: SwaggerHub User Management API
  slug: open-swaggerhub-user-management
common:
- group: agent
  href: https://artifacts.apis.io/swaggerhub/well-known/swaggerhub-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/swaggerhub-well-known.yml
- group: design
  href: https://artifacts.apis.io/swaggerhub/rules/swaggerhub-rules.yml
  title: ''
  type: Spectral
  url: rules/swaggerhub-rules.yml
- group: design
  href: https://artifacts.apis.io/swaggerhub/rules/swaggerhub-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/swaggerhub-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/swaggerhub/json-ld/swaggerhub-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/swaggerhub-context.jsonld
- group: design
  href: https://artifacts.apis.io/swaggerhub/vocabulary/swaggerhub-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/swaggerhub-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/swaggerhub/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/swaggerhub/asyncapi/swaggerhub-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/swaggerhub-webhooks.yml
- group: design
  href: https://artifacts.apis.io/swaggerhub/data-model/swaggerhub-data-model.yml
  title: ''
  type: DataModel
  url: data-model/swaggerhub-data-model.yml
- group: build
  href: https://artifacts.apis.io/swaggerhub/cli/swaggerhub-cli.yml
  title: ''
  type: CLI
  url: cli/swaggerhub-cli.yml
- group: design
  href: https://artifacts.apis.io/swaggerhub/errors/swaggerhub-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/swaggerhub-problem-types.yml
- group: design
  href: https://artifacts.apis.io/swaggerhub/conformance/swaggerhub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/swaggerhub-conformance.yml
- group: other
  href: https://artifacts.apis.io/swaggerhub/overlays/swaggerhub-search-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/swaggerhub-search-api-certification-overlay.yaml
- group: other
  href: https://artifacts.apis.io/swaggerhub/hosts/swaggerhub-hosts.yml
  title: ''
  type: Hosts
  url: hosts/swaggerhub-hosts.yml
- group: other
  href: https://artifacts.apis.io/swaggerhub/vendors/swaggerhub-vendors.yml
  title: ''
  type: Vendors
  url: vendors/swaggerhub-vendors.yml
- group: build
  href: https://artifacts.apis.io/swaggerhub/packages/swaggerhub-packages.yml
  title: ''
  type: SDKs
  url: packages/swaggerhub-packages.yml
- group: build
  href: https://artifacts.apis.io/swaggerhub/packages/swaggerhub-packages.yml
  title: ''
  type: Packages
  url: packages/swaggerhub-packages.yml
- group: commercial
  href: https://artifacts.apis.io/swaggerhub/plans/swaggerhub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/swaggerhub-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/swaggerhub/rate-limits/swaggerhub-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/swaggerhub-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/swaggerhub/finops/swaggerhub-finops.yml
  title: ''
  type: FinOps
  url: finops/swaggerhub-finops.yml
- group: other
  href: https://artifacts.apis.io/swaggerhub/capabilities/swaggerhub-capability-edges.yml
  title: SwaggerHub Business Capability Map
  type: CapabilityMap
  url: capabilities/swaggerhub-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/swaggerhub/overview
- group: agent
  href: https://artifacts.apis.io/swaggerhub/agentic-access/swaggerhub-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/swaggerhub-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/swaggerhub/security/swaggerhub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swaggerhub-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/swaggerhub/authentication/swaggerhub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/swaggerhub-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/smartbear
- group: start
  title: ''
  type: Portal
  url: https://swagger.io/tools/swaggerhub/
- group: docs
  title: ''
  type: Documentation
  url: https://support.smartbear.com/swaggerhub/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://support.smartbear.com/swaggerhub/docs/en/get-started.html
- group: commercial
  title: ''
  type: Pricing
  url: https://swagger.io/product/pricing/
- group: company
  title: ''
  type: Blog
  url: https://swagger.io/blog/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.swaggerhub.com/
- group: operate
  title: ''
  type: Support
  url: https://support.smartbear.com/swaggerhub/
- group: build
  title: ''
  type: Integrations
  url: https://swagger.io/tools/swaggerhub/integrations/
- group: build
  title: ''
  type: CLI
  url: https://github.com/SmartBear/swaggerhub-cli
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/swagger-api
- group: docs
  title: ''
  type: OpenAPI Specification
  url: https://swagger.io/specification/
- group: company
  title: ''
  type: About
  url: https://swagger.io/about/
- group: commercial
  title: ''
  type: License
  url: https://swagger.io/license/
- group: commercial
  href: https://artifacts.apis.io/swaggerhub/terms/swaggerhub-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/swaggerhub-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/swaggerhub/data-license/swaggerhub-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/swaggerhub-data-license.yml
- group: company
  title: ''
  type: Website
  url: https://swagger.io/tools/swaggerhub/
created: '2026-03-03'
description: SwaggerHub is SmartBear's enterprise collaborative API design and documentation platform built around the OpenAPI specification. It provides tools for designing, building, documenting, and consuming RESTful APIs with support for OpenAPI 2.0, OpenAPI 3.0, OpenAPI 3.1, and AsyncAPI specifications. The platform offers automated validation, team collaboration, lifecycle management, integrations with CI/CD pipelines, and an organizational API registry.
examples:
- key_count: 3
  name: SwaggerHub Create Api Example
  slug: swaggerhub-create-api-example
- key_count: 3
  name: SwaggerHub Search Apis Example
  slug: swaggerhub-search-apis-example
finops:
- has_sources: true
  method: derived
  name: SwaggerHub Finops
  primary_unit: ''
  service_category: ''
  slug: swaggerhub-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/swaggerhub.png
json_schemas:
- name: SwaggerHub API Entry
  property_count: 8
  slug: swaggerhub-api-entry
- name: ApiSourceControlFileAssociation
  property_count: 11
  slug: swaggerhub-api-source-control-file-association
- name: ApisJson
  property_count: 3
  slug: swaggerhub-apis-json
- name: ClosableComment
  property_count: 9
  slug: swaggerhub-closable-comment
- name: Comment
  property_count: 6
  slug: swaggerhub-comment
- name: DirectoryTreeResponse
  property_count: 5
  slug: swaggerhub-directory-tree-response
- name: ForkVersion
  property_count: 5
  slug: swaggerhub-fork-version
- name: GitHubIntegration
  property_count: 21
  slug: swaggerhub-git-hub-integration
- name: IntegrationConfig
  property_count: 4
  slug: swaggerhub-integration-config
- name: Integration
  property_count: 4
  slug: swaggerhub-integration
- name: MemberInvite
  property_count: 2
  slug: swaggerhub-member-invite
- name: NewComment
  property_count: 2
  slug: swaggerhub-new-comment
- name: NewProject
  property_count: 2
  slug: swaggerhub-new-project
- name: NewTeam
  property_count: 2
  slug: swaggerhub-new-team
- name: NewVersion
  property_count: 2
  slug: swaggerhub-new-version
- name: OrgMember
  property_count: 5
  slug: swaggerhub-org-member
- name: Project
  property_count: 6
  slug: swaggerhub-project
- name: Team
  property_count: 4
  slug: swaggerhub-team
- name: TemplateWrapper
  property_count: 5
  slug: swaggerhub-template-wrapper
- name: VisibilitySettings
  property_count: 1
  slug: swaggerhub-visibility-settings
json_structures:
- name: SwaggerHub Api Entry Structure
  property_count: 0
  slug: swaggerhub-api-entry-structure
jsonld:
- class_count: 0
  name: Swaggerhub Context
  property_count: 25
  slug: swaggerhub-context
layout: provider
modified: '2026-05-19'
name: SwaggerHub
nav: Providers
network: true
overview: 'SwaggerHub publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Domains API, Integrations API, Organizations API, and 9 more. Tagged areas include API Design, API Management, API Registry, Developer Tools, and Documentation.


  The SwaggerHub catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  SwaggerHub''s developer surface includes CLI, authentication, developer portal, documentation, getting-started guide, pricing, engineering blog, and 34 more developer resources.'
plans:
- name: SwaggerHub Plans Pricing
  plan_count: 0
  slug: swaggerhub-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 5
  name: SwaggerHub Rate Limits
  slug: swaggerhub-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SwaggerHub — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: swaggerhub-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: SwaggerHub API Rules
  rule_count: 9
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 5
  slug: swaggerhub-rules
score:
  band: developing
  composite: 52.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 51.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.75
  coverage:
    artifact_dirs: 41
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 14.9
    contract_governance: 31.8
    contract_quality: 67.6
    developer_ergonomics: 83.0
    discoverability: 71.4
    operational_transparency: 33.3
  previous_composite: 52.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/swaggerhub/swaggerhub-2026-06-20T194753.png
security:
- kind: authentication
  name: SwaggerHub Authentication
  slug: swaggerhub-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SwaggerHub Domain Security
  slug: swaggerhub-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: swaggerhub-create-and-execute-integration
  slug: swaggerhub-create-and-execute-integration
  url: https://artifacts.apis.io/swaggerhub/skills/swaggerhub-create-and-execute-integration.md
- name: swaggerhub-create-project-with-spec
  slug: swaggerhub-create-project-with-spec
  url: https://artifacts.apis.io/swaggerhub/skills/swaggerhub-create-project-with-spec.md
- name: swaggerhub-publish-api
  slug: swaggerhub-publish-api
  url: https://artifacts.apis.io/swaggerhub/skills/swaggerhub-publish-api.md
- name: swaggerhub-save-and-retrieve-template
  slug: swaggerhub-save-and-retrieve-template
  url: https://artifacts.apis.io/swaggerhub/skills/swaggerhub-save-and-retrieve-template.md
slug: swaggerhub
tags:
- API Design
- API Management
- API Registry
- Developer Tools
- Documentation
- OpenAPI
- SmartBear
website: https://swagger.io/tools/swaggerhub/
---
