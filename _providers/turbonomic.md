---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.8
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 168
  human_in_the_loop: 2
  name: IBM Turbonomic Agentic Access
  operation_count: 450
  slug: turbonomic-agentic-access
  summary_line: 450 operations · 168 acting · 2 human-in-the-loop
api_count: 3
apis:
- baseURL: https://{turbonomic_host}/api/v3
  baseurl_source: declared
  description: Retrieve, accept, and reject optimization actions
  name: IBM Turbonomic Actions API
  slug: turbonomic-actions-api
- baseURL: https://{turbonomic_host}/api/v3
  baseurl_source: declared
  description: Authenticate and manage sessions
  name: IBM Turbonomic Authentication API
  slug: turbonomic-authentication-api
- baseURL: https://{turbonomic_host}/api/v3
  baseurl_source: declared
  description: Query and manage entities (VMs, containers, applications, storage)
  name: IBM Turbonomic Entities API
  slug: turbonomic-entities-api
- baseURL: https://{turbonomic_host}/api/v3
  baseurl_source: declared
  description: Create and manage logical groups of entities
  name: IBM Turbonomic Groups API
  slug: turbonomic-groups-api
- baseURL: https://{turbonomic_host}/api/v3
  baseurl_source: declared
  description: Access Turbonomic markets and projected states
  name: IBM Turbonomic Markets API
  slug: turbonomic-markets-api
- baseURL: https://{turbonomic_host}/api/v3
  baseurl_source: declared
  description: Manage automation and placement policies
  name: IBM Turbonomic Policies API
  slug: turbonomic-policies-api
- baseURL: https://{turbonomic_host}/api/v3
  baseurl_source: declared
  description: Retrieve historical and projected resource statistics
  name: IBM Turbonomic Statistics API
  slug: turbonomic-statistics-api
- baseURL: https://{turbonomic_host}/api/v3
  baseurl_source: declared
  description: Manage discovery targets and integrations
  name: IBM Turbonomic Targets API
  slug: turbonomic-targets-api
- baseURL: https://{turbonomic_host}/api/v3
  baseurl_source: declared
  description: Manage resource and hardware templates
  name: IBM Turbonomic Templates API
  slug: turbonomic-templates-api
- baseURL: https://{turbonomic_host}/api/v3
  baseurl_source: declared
  description: Explore infrastructure topology and supply chains
  name: IBM Turbonomic Topology API
  slug: turbonomic-topology-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Admin API from IBM Turbonomic — 9 operation(s) for admin.
  name: IBM Turbonomic Admin API
  slug: turbonomic-admin-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Authorization API from IBM Turbonomic — 2 operation(s) for authorization.
  name: IBM Turbonomic Authorization API
  slug: turbonomic-authorization-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Business Units API from IBM Turbonomic — 8 operation(s) for business units.
  name: IBM Turbonomic Business Units API
  slug: turbonomic-business-units-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Clients API from IBM Turbonomic — 4 operation(s) for clients.
  name: IBM Turbonomic Clients API
  slug: turbonomic-clients-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The [IN DEVELOPMENT] API from IBM Turbonomic — 106 operation(s) for [in development].
  name: IBM Turbonomic [IN DEVELOPMENT] API
  slug: turbonomic-in-development-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The [INTERNAL USE - NOT SUPPORTED] API from IBM Turbonomic — 36 operation(s) for [internal use - not supported].
  name: IBM Turbonomic [INTERNAL USE - NOT SUPPORTED] API
  slug: turbonomic-internal-use-not-supported-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Licenses API from IBM Turbonomic — 3 operation(s) for licenses.
  name: IBM Turbonomic Licenses API
  slug: turbonomic-licenses-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Notifications API from IBM Turbonomic — 3 operation(s) for notifications.
  name: IBM Turbonomic Notifications API
  slug: turbonomic-notifications-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Parking API from IBM Turbonomic — 5 operation(s) for parking.
  name: IBM Turbonomic Parking API
  slug: turbonomic-parking-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Plan Destinations API from IBM Turbonomic — 2 operation(s) for plan destinations.
  name: IBM Turbonomic Plan Destinations API
  slug: turbonomic-plan-destinations-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Reporting API from IBM Turbonomic — 1 operation(s) for reporting.
  name: IBM Turbonomic Reporting API
  slug: turbonomic-reporting-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Reservations API from IBM Turbonomic — 3 operation(s) for reservations.
  name: IBM Turbonomic Reservations API
  slug: turbonomic-reservations-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Reserved Instances API from IBM Turbonomic — 3 operation(s) for reserved instances.
  name: IBM Turbonomic Reserved Instances API
  slug: turbonomic-reserved-instances-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Savings Investments API from IBM Turbonomic — 1 operation(s) for savings investments.
  name: IBM Turbonomic Savings Investments API
  slug: turbonomic-savings-investments-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Scenarios API from IBM Turbonomic — 2 operation(s) for scenarios.
  name: IBM Turbonomic Scenarios API
  slug: turbonomic-scenarios-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Schedule API from IBM Turbonomic — 6 operation(s) for schedule.
  name: IBM Turbonomic Schedule API
  slug: turbonomic-schedule-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Search API from IBM Turbonomic — 4 operation(s) for search.
  name: IBM Turbonomic Search API
  slug: turbonomic-search-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Settings API from IBM Turbonomic — 3 operation(s) for settings.
  name: IBM Turbonomic Settings API
  slug: turbonomic-settings-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Settings Policies API from IBM Turbonomic — 2 operation(s) for settings policies.
  name: IBM Turbonomic Settings Policies API
  slug: turbonomic-settings-policies-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Stats API from IBM Turbonomic — 2 operation(s) for stats.
  name: IBM Turbonomic Stats API
  slug: turbonomic-stats-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Supply Chains API from IBM Turbonomic — 3 operation(s) for supply chains.
  name: IBM Turbonomic Supply Chains API
  slug: turbonomic-supply-chains-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Sustainability API from IBM Turbonomic — 3 operation(s) for sustainability.
  name: IBM Turbonomic Sustainability API
  slug: turbonomic-sustainability-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Tags API from IBM Turbonomic — 4 operation(s) for tags.
  name: IBM Turbonomic Tags API
  slug: turbonomic-tags-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Topology Definitions API from IBM Turbonomic — 2 operation(s) for topology definitions.
  name: IBM Turbonomic Topology Definitions API
  slug: turbonomic-topology-definitions-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Users API from IBM Turbonomic — 10 operation(s) for users.
  name: IBM Turbonomic Users API
  slug: turbonomic-users-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Workflows API from IBM Turbonomic — 4 operation(s) for workflows.
  name: IBM Turbonomic Workflows API
  slug: turbonomic-workflows-api
artifact_total: 98
collections:
- collection_type: postman
  name: Turbonomic REST Actions API
  slug: postman-turbonomic-actions-api
- collection_type: postman
  name: Turbonomic REST Actions Authentication API
  slug: postman-turbonomic-authentication-api
- collection_type: postman
  name: Turbonomic REST Actions Entities API
  slug: postman-turbonomic-entities-api
- collection_type: postman
  name: Turbonomic REST Actions Groups API
  slug: postman-turbonomic-groups-api
- collection_type: postman
  name: Turbonomic REST Actions Markets API
  slug: postman-turbonomic-markets-api
- collection_type: postman
  name: Turbonomic REST Actions Policies API
  slug: postman-turbonomic-policies-api
- collection_type: postman
  name: Turbonomic REST Actions Statistics API
  slug: postman-turbonomic-statistics-api
- collection_type: postman
  name: Turbonomic REST Actions Targets API
  slug: postman-turbonomic-targets-api
- collection_type: postman
  name: Turbonomic REST Actions Templates API
  slug: postman-turbonomic-templates-api
- collection_type: postman
  name: Turbonomic REST Actions Topology API
  slug: postman-turbonomic-topology-api
- collection_type: open
  name: Turbonomic REST Actions API
  slug: open-turbonomic-actions-api
- collection_type: open
  name: Turbonomic REST Actions Authentication API
  slug: open-turbonomic-authentication-api
- collection_type: open
  name: Turbonomic REST Actions Entities API
  slug: open-turbonomic-entities-api
- collection_type: open
  name: Turbonomic REST Actions Groups API
  slug: open-turbonomic-groups-api
- collection_type: open
  name: Turbonomic REST Actions Markets API
  slug: open-turbonomic-markets-api
- collection_type: open
  name: Turbonomic REST Actions Policies API
  slug: open-turbonomic-policies-api
- collection_type: open
  name: Turbonomic REST API
  slug: open-turbonomic-rest-api
- collection_type: open
  name: Turbonomic REST Actions Statistics API
  slug: open-turbonomic-statistics-api
- collection_type: open
  name: Turbonomic REST Actions Targets API
  slug: open-turbonomic-targets-api
- collection_type: open
  name: Turbonomic REST Actions Templates API
  slug: open-turbonomic-templates-api
- collection_type: open
  name: Turbonomic REST Actions Topology API
  slug: open-turbonomic-topology-api
common:
- group: design
  href: https://artifacts.apis.io/turbonomic/rules/turbonomic-rules.yml
  title: ''
  type: Spectral
  url: rules/turbonomic-rules.yml
- group: design
  href: https://artifacts.apis.io/turbonomic/rules/turbonomic-rest-api-rules.yml
  title: ''
  type: Spectral
  url: rules/turbonomic-rest-api-rules.yml
- group: design
  href: https://artifacts.apis.io/turbonomic/rules/turbonomic-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/turbonomic-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/turbonomic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/turbonomic/data-model/turbonomic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/turbonomic-data-model.yml
- group: design
  href: https://artifacts.apis.io/turbonomic/conventions/turbonomic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/turbonomic-conventions.yml
- group: auth
  href: https://artifacts.apis.io/turbonomic/security/turbonomic-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/turbonomic-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/turbonomic/errors/turbonomic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/turbonomic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/turbonomic/conformance/turbonomic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/turbonomic-conformance.yml
- group: agent
  href: https://artifacts.apis.io/turbonomic/llms/turbonomic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/turbonomic-llms.txt
- group: auth
  href: https://artifacts.apis.io/turbonomic/well-known/turbonomic-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/turbonomic-security.txt
- group: agent
  href: https://artifacts.apis.io/turbonomic/well-known/turbonomic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/turbonomic-well-known.yml
- group: other
  href: https://artifacts.apis.io/turbonomic/hosts/turbonomic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/turbonomic-hosts.yml
- group: build
  href: https://artifacts.apis.io/turbonomic/integrations/turbonomic-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/turbonomic-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/turbonomic/vendors/turbonomic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/turbonomic-vendors.yml
- group: build
  href: https://artifacts.apis.io/turbonomic/packages/turbonomic-packages.yml
  title: ''
  type: SDKs
  url: packages/turbonomic-packages.yml
- group: build
  href: https://artifacts.apis.io/turbonomic/packages/turbonomic-packages.yml
  title: ''
  type: Packages
  url: packages/turbonomic-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.ibm.com/products/turbonomic/integrations/webhooks
- group: start
  title: ''
  type: SignUp
  url: https://www.ibm.com/account/reg/signup?formid=urx-53965
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ibm.com/
- group: commercial
  href: https://artifacts.apis.io/turbonomic/plans/turbonomic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/turbonomic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/turbonomic/rate-limits/turbonomic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/turbonomic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/turbonomic/finops/turbonomic-finops.yml
  title: ''
  type: FinOps
  url: finops/turbonomic-finops.yml
- group: other
  href: https://artifacts.apis.io/turbonomic/capabilities/turbonomic-capability-edges.yml
  title: IBM Turbonomic Business Capability Map
  type: CapabilityMap
  url: capabilities/turbonomic-capability-edges.yml
- group: other
  title: Ibm
  type: ParentCompany
  url: https://apis.io/providers/ibm/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/ibm-turbonomic/overview
- group: agent
  href: https://artifacts.apis.io/turbonomic/agentic-access/turbonomic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/turbonomic-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/turbonomic/security/turbonomic-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/turbonomic-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/turbonomic/security/turbonomic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/turbonomic-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/turbonomic/authentication/turbonomic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/turbonomic-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/turbonomic
- group: company
  title: ''
  type: Website
  url: https://www.ibm.com/products/turbonomic
- group: docs
  title: ''
  type: Documentation
  url: https://www.ibm.com/docs/en/tarm/8.19.3
- group: docs
  title: ''
  type: SwaggerUI
  url: https://try.turbonomic.io/apidoc/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ibm.com/docs/en/tarm/8.13.0?topic=reference-getting-started-turbonomic-rest-api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/turbonomic
- group: company
  title: ''
  type: Blog
  url: https://www.ibm.com/blog/turbonomic/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ibm.com/products/turbonomic/pricing
- group: other
  title: ''
  type: Marketplace
  url: https://aws.amazon.com/marketplace/pp/prodview-5r3k3snu4ttnm
- group: operate
  title: ''
  type: Support
  url: https://www.ibm.com/mysupport/s/topic/0TO0z000000ZnCCGA0/turbonomic-application-resource-management
- group: operate
  title: ''
  type: Community
  url: https://developer.ibm.com/components/turbonomic/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ibm.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ibm.com/privacy
- group: docs
  href: https://artifacts.apis.io/turbonomic/openapi/_original/turbonomic-rest-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/turbonomic-rest-api-openapi.yml
- group: other
  href: https://artifacts.apis.io/turbonomic/crd/charts.helm.k8s.io_xls.yaml
  title: ''
  type: KubernetesCRD
  url: crd/charts.helm.k8s.io_xls.yaml
- group: design
  href: https://artifacts.apis.io/turbonomic/vocabulary/turbonomic-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/turbonomic-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/turbonomic/json-ld/turbonomic-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/turbonomic-context.jsonld
- group: docs
  href: https://artifacts.apis.io/turbonomic/json-schema/turbonomic-entity-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/turbonomic-entity-schema.json
- group: docs
  href: https://artifacts.apis.io/turbonomic/json-schema/turbonomic-action-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/turbonomic-action-schema.json
crds:
- name: charts.helm.k8s.io xls
  url: https://artifacts.apis.io/turbonomic/crd/charts.helm.k8s.io_xls.yaml
created: '2026-03-16'
description: IBM Turbonomic is an Application Resource Management (ARM) platform that uses AI-powered automation to continuously analyze and optimize application performance and cloud costs across hybrid and multi-cloud environments. Turbonomic provides a comprehensive REST API enabling programmatic access to resource management data, workload actions, markets, policies, groups, templates, and topology information. The platform integrates with AWS, Azure, GCP, Kubernetes, VMware, and dozens of APM and ITSM tools.
examples:
- key_count: 2
  name: IBM Turbonomic Creategroup Example
  slug: turbonomic-createGroup-example
- key_count: 2
  name: IBM Turbonomic Getentities Example
  slug: turbonomic-getEntities-example
- key_count: 2
  name: IBM Turbonomic Getentitystats Example
  slug: turbonomic-getEntityStats-example
- key_count: 2
  name: IBM Turbonomic Getmarketactions Example
  slug: turbonomic-getMarketActions-example
- key_count: 2
  name: IBM Turbonomic Loginuser Example
  slug: turbonomic-loginUser-example
finops:
- has_sources: true
  method: derived
  name: IBM Turbonomic Finops
  primary_unit: ''
  service_category: ''
  slug: turbonomic-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/turbonomic.png
json_schemas:
- name: ActionApiDTO
  property_count: 47
  slug: turbonomic-action-api-dto
- name: ActionApiInputDTO
  property_count: 40
  slug: turbonomic-action-api-input-dto
- name: ActionFilter
  property_count: 2
  slug: turbonomic-action-filter
- name: Turbonomic Action
  property_count: 14
  slug: turbonomic-action
- name: AuthToken
  property_count: 4
  slug: turbonomic-auth-token
- name: Turbonomic Entity
  property_count: 10
  slug: turbonomic-entity
- name: GroupApiDTO
  property_count: 34
  slug: turbonomic-group-api-dto
- name: GroupInput
  property_count: 5
  slug: turbonomic-group-input
- name: Group
  property_count: 5
  slug: turbonomic-group
- name: Market
  property_count: 4
  slug: turbonomic-market
- name: ParkableEntityApiDTO
  property_count: 34
  slug: turbonomic-parkable-entity-api-dto
- name: ParkableEntityDetailsApiDTO
  property_count: 34
  slug: turbonomic-parkable-entity-details-api-dto
- name: PolicyApiDTO
  property_count: 20
  slug: turbonomic-policy-api-dto
- name: PolicyInput
  property_count: 3
  slug: turbonomic-policy-input
- name: Policy
  property_count: 4
  slug: turbonomic-policy
- name: StatFilter
  property_count: 2
  slug: turbonomic-stat-filter
- name: StatSnapshot
  property_count: 2
  slug: turbonomic-stat-snapshot
- name: Target
  property_count: 5
  slug: turbonomic-target
- name: TemplateInput
  property_count: 2
  slug: turbonomic-template-input
- name: Template
  property_count: 4
  slug: turbonomic-template
- name: TopologyDefinition
  property_count: 3
  slug: turbonomic-topology-definition
json_structures:
- name: IBM Turbonomic Action Structure
  property_count: 0
  slug: turbonomic-action-structure
- name: IBM Turbonomic Entity Structure
  property_count: 0
  slug: turbonomic-entity-structure
jsonld:
- class_count: 0
  name: Turbonomic Context
  property_count: 7
  slug: turbonomic-context
layout: provider
modified: '2026-08-21'
name: IBM Turbonomic
nav: Providers
network: true
overview: 'IBM Turbonomic publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 36 APIs, including Actions API, Authentication API, Entities API, and 33 more. Tagged areas include Application Resource Management, Cloud Cost Optimization, Cloud Management, Hybrid Cloud, and IBM.


  The IBM Turbonomic catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  IBM Turbonomic''s developer surface includes signup flow, authentication, documentation, getting-started guide, engineering blog, pricing, support, and 42 more developer resources.'
plans:
- name: IBM Turbonomic Plans Pricing
  plan_count: 4
  slug: turbonomic-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: IBM Turbonomic Rate Limits
  slug: turbonomic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: IBM Turbonomic — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: turbonomic-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: IBM Turbonomic — rest api rules
  rule_count: 12
  severity_counts:
    error: 2
    hint: 0
    info: 3
    warn: 7
  slug: turbonomic-rest-api-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: IBM Turbonomic API Rules
  rule_count: 64
  severity_counts:
    error: 47
    hint: 0
    info: 4
    warn: 13
  slug: turbonomic-rules
score:
  band: strong
  composite: 56.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.47
  coverage:
    artifact_dirs: 41
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 55.5
    developer_ergonomics: 65.7
    discoverability: 89.3
    operational_transparency: 28.6
  previous_composite: 56.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 36
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/turbonomic/turbonomic-2026-06-20T195852.png
security:
- kind: authentication
  name: IBM Turbonomic Authentication
  slug: turbonomic-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: IBM Turbonomic Domain Security
  slug: turbonomic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: IBM Turbonomic Vulnerability Disclosure
  slug: turbonomic-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 2
skills:
- name: turbonomic-inspect-entity
  slug: turbonomic-inspect-entity
- name: turbonomic-review-and-execute-actions
  slug: turbonomic-review-and-execute-actions
slug: turbonomic
tags:
- Application Resource Management
- Cloud Cost Optimization
- Cloud Management
- Hybrid Cloud
- IBM
- Kubernetes
- Multi-Cloud
- Workload Optimization
website: https://www.ibm.com/products/turbonomic
---
