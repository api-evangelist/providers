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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: full
    pagination_ratio: paginated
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
  score: 29.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Crossplane Agentic Access
  operation_count: 31
  slug: crossplane-agentic-access
  summary_line: 31 operations · 17 acting
api_count: 1
apis:
- baseURL: https://kubernetes.default.svc
  baseurl_source: declared
  description: 'CompositeResourceDefinitions (XRDs) extend the Kubernetes API with new custom resource types. An XRD defines the schema and API surface for a composite resource and an optional namespace-scoped claim '
  name: Crossplane CompositeResourceDefinitions API
  slug: crossplane-compositeresourcedefinitions-api
- baseURL: https://kubernetes.default.svc
  baseurl_source: declared
  description: Compositions define how to compose a set of managed resources or Composition Functions into a higher-level composite resource. A Composition acts as a template that maps fields from a composite resour
  name: Crossplane Compositions API
  slug: crossplane-compositions-api
- baseURL: https://kubernetes.default.svc
  baseurl_source: declared
  description: Configurations are Crossplane packages that bundle Compositions and CompositeResourceDefinitions together into a distributable unit that can be installed into a Crossplane control plane.
  name: Crossplane Configurations API
  slug: crossplane-configurations-api
- baseURL: https://kubernetes.default.svc
  baseurl_source: declared
  description: DeploymentRuntimeConfigs customize the runtime behavior of Provider and Function deployments, including replica counts, resource limits, service account annotations, and pod template overrides.
  name: Crossplane DeploymentRuntimeConfigs API
  slug: crossplane-deploymentruntimeconfigs-api
- baseURL: https://kubernetes.default.svc
  baseurl_source: declared
  description: EnvironmentConfigs provide shared configuration data that can be referenced by Compositions via environment patches, enabling reusable configuration across multiple Compositions.
  name: Crossplane EnvironmentConfigs API
  slug: crossplane-environmentconfigs-api
- baseURL: https://kubernetes.default.svc
  baseurl_source: declared
  description: Functions are Crossplane packages that contain Composition Functions, which are OCI container images invoked during composition to perform advanced resource templating and transformation logic.
  name: Crossplane Functions API
  slug: crossplane-functions-api
- baseURL: https://kubernetes.default.svc
  baseurl_source: declared
  description: Providers are Crossplane packages that install controllers and CRDs for managing resources on a specific infrastructure platform such as AWS, GCP, or Azure.
  name: Crossplane Providers API
  slug: crossplane-providers-api
artifact_total: 39
collections:
- collection_type: postman
  name: Crossplane Kubernetes CompositeResourceDefinitions API
  slug: postman-crossplane-compositeresourcedefinitions-api
- collection_type: postman
  name: Crossplane Kubernetes CompositeResourceDefinitions Compositions API
  slug: postman-crossplane-compositions-api
- collection_type: postman
  name: Crossplane Kubernetes CompositeResourceDefinitions Configurations API
  slug: postman-crossplane-configurations-api
- collection_type: postman
  name: Crossplane Kubernetes CompositeResourceDefinitions DeploymentRuntimeConfigs API
  slug: postman-crossplane-deploymentruntimeconfigs-api
- collection_type: postman
  name: Crossplane Kubernetes CompositeResourceDefinitions EnvironmentConfigs API
  slug: postman-crossplane-environmentconfigs-api
- collection_type: postman
  name: Crossplane Kubernetes CompositeResourceDefinitions Functions API
  slug: postman-crossplane-functions-api
- collection_type: postman
  name: Crossplane Kubernetes CompositeResourceDefinitions Providers API
  slug: postman-crossplane-providers-api
- collection_type: open
  name: Crossplane Kubernetes CompositeResourceDefinitions API
  slug: open-crossplane-compositeresourcedefinitions-api
- collection_type: open
  name: Crossplane Kubernetes CompositeResourceDefinitions Compositions API
  slug: open-crossplane-compositions-api
- collection_type: open
  name: Crossplane Kubernetes CompositeResourceDefinitions Configurations API
  slug: open-crossplane-configurations-api
- collection_type: open
  name: Crossplane Kubernetes CompositeResourceDefinitions DeploymentRuntimeConfigs API
  slug: open-crossplane-deploymentruntimeconfigs-api
- collection_type: open
  name: Crossplane Kubernetes CompositeResourceDefinitions EnvironmentConfigs API
  slug: open-crossplane-environmentconfigs-api
- collection_type: open
  name: Crossplane Kubernetes CompositeResourceDefinitions Functions API
  slug: open-crossplane-functions-api
- collection_type: open
  name: Crossplane Kubernetes API
  slug: open-crossplane-kubernetes-api
- collection_type: open
  name: Crossplane Kubernetes CompositeResourceDefinitions Providers API
  slug: open-crossplane-providers-api
common:
- group: design
  href: https://artifacts.apis.io/crossplane/rules/crossplane-rules.yml
  title: ''
  type: Spectral
  url: rules/crossplane-rules.yml
- group: design
  href: https://artifacts.apis.io/crossplane/rules/crossplane-kubernetes-api-rules.yml
  title: ''
  type: Spectral
  url: rules/crossplane-kubernetes-api-rules.yml
- group: design
  href: https://artifacts.apis.io/crossplane/rules/crossplane-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/crossplane-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/crossplane/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/crossplane/data-model/crossplane-data-model.yml
  title: ''
  type: DataModel
  url: data-model/crossplane-data-model.yml
- group: build
  href: https://artifacts.apis.io/crossplane/cli/crossplane-cli.yml
  title: ''
  type: CLI
  url: cli/crossplane-cli.yml
- group: design
  href: https://artifacts.apis.io/crossplane/errors/crossplane-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/crossplane-problem-types.yml
- group: design
  href: https://artifacts.apis.io/crossplane/conformance/crossplane-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crossplane-conformance.yml
- group: other
  href: https://artifacts.apis.io/crossplane/hosts/crossplane-hosts.yml
  title: ''
  type: Hosts
  url: hosts/crossplane-hosts.yml
- group: build
  href: https://artifacts.apis.io/crossplane/integrations/crossplane-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/crossplane-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/crossplane/vendors/crossplane-vendors.yml
  title: ''
  type: Vendors
  url: vendors/crossplane-vendors.yml
- group: build
  href: https://artifacts.apis.io/crossplane/packages/crossplane-packages.yml
  title: ''
  type: SDKs
  url: packages/crossplane-packages.yml
- group: build
  href: https://artifacts.apis.io/crossplane/packages/crossplane-packages.yml
  title: ''
  type: Packages
  url: packages/crossplane-packages.yml
- group: commercial
  href: https://artifacts.apis.io/crossplane/plans/crossplane-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crossplane-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/crossplane/rate-limits/crossplane-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crossplane-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/crossplane/finops/crossplane-finops.yml
  title: ''
  type: FinOps
  url: finops/crossplane-finops.yml
- group: other
  href: https://artifacts.apis.io/crossplane/capabilities/crossplane-capability-edges.yml
  title: Crossplane Business Capability Map
  type: CapabilityMap
  url: capabilities/crossplane-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/crossplane/crossplane/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/crossplane/crossplane/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/crossplane/crossplane/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/crossplane/crossplane/blob/main/CONTRIBUTING.md
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/crossplane/overview
- group: agent
  href: https://artifacts.apis.io/crossplane/agentic-access/crossplane-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/crossplane-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/crossplane/security/crossplane-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crossplane-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/crossplane/authentication/crossplane-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crossplane-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/crossplane
- group: docs
  href: https://artifacts.apis.io/crossplane/json-schema/crossplane-composition-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/crossplane-composition-schema.json
- group: docs
  href: https://artifacts.apis.io/crossplane/json-schema/crossplane-xrd-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/crossplane-xrd-schema.json
- group: docs
  href: https://artifacts.apis.io/crossplane/json-schema/crossplane-provider-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/crossplane-provider-schema.json
- group: design
  href: https://artifacts.apis.io/crossplane/json-ld/crossplane-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/crossplane-context.jsonld
- group: design
  href: https://artifacts.apis.io/crossplane/vocabulary/crossplane-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/crossplane-vocabulary.yml
- group: company
  title: ''
  type: Website
  url: https://www.crossplane.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.crossplane.io/latest/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.crossplane.io/latest/get-started/get-started-with-composition/
- group: docs
  title: ''
  type: Reference
  url: https://docs.crossplane.io/latest/api/
- group: company
  title: ''
  type: Blog
  url: https://blog.crossplane.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/crossplane
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/crossplane/crossplane
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/crossplane/crossplane/releases
- group: operate
  title: ''
  type: Community
  url: https://docs.crossplane.io/latest/learn/
- group: other
  title: ''
  type: Contributing
  url: https://docs.crossplane.io/contribute/contribute/
- group: commercial
  title: ''
  type: License
  url: https://github.com/crossplane/crossplane/blob/main/LICENSE
- group: other
  title: ''
  type: CNCF
  url: https://www.cncf.io/projects/crossplane/
- group: commercial
  href: https://artifacts.apis.io/crossplane/terms/crossplane-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crossplane-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/crossplane/data-license/crossplane-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/crossplane-data-license.yml
coverage:
  checked: '2026-12-08'
  detail: Documentation is served as a JavaScript-rendered site with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.crossplane.io/latest/api/
  reason: js-rendered-docs
  state: unreadable
created: '2025-01-01'
description: Crossplane is a graduated CNCF open-source Kubernetes add-on that transforms a cluster into a universal control plane for cloud infrastructure, services, and applications. Crossplane introduces custom resources including CompositeResourceDefinitions (XRDs), Compositions, Claims, Providers, ProviderConfigs, Configurations, Functions, and EnvironmentConfigs, allowing platform teams to author self-service platform APIs that compose managed resources across AWS, GCP, Azure, and other providers using Kubernetes-style declarative configuration.
finops:
- has_sources: false
  method: generated
  name: Crossplane Finops
  primary_unit: request
  service_category: API
  slug: crossplane-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/crossplane.png
json_schemas:
- name: Crossplane Composition
  property_count: 4
  slug: crossplane-composition
- name: Crossplane Provider Configuration
  property_count: 0
  slug: crossplane-provider
- name: Crossplane CompositeResourceDefinition (XRD)
  property_count: 4
  slug: crossplane-xrd
jsonld:
- class_count: 6
  name: Crossplane Context
  property_count: 17
  slug: crossplane-context
layout: provider
modified: '2026-05-19'
name: Crossplane
nav: Providers
network: true
overview: 'Crossplane publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including CompositeResourceDefinitions API, Compositions API, Configurations API, and 4 more. Tagged areas include Apache 2.0, CNCF, Cloud-Native, COMPOSITION, and Control Plane.


  The Crossplane catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Crossplane''s developer surface includes CLI, authentication, documentation, getting-started guide, engineering blog, changelog, and 39 more developer resources.'
plans:
- name: Crossplane Plans Pricing
  plan_count: 3
  slug: crossplane-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 5
  name: Crossplane Rate Limits
  slug: crossplane-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Crossplane — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: crossplane-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Crossplane — kubernetes api rules
  rule_count: 7
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 2
  slug: crossplane-kubernetes-api-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Crossplane API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: crossplane-rules
score:
  band: developing
  composite: 53.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 15.1
      score: 18.0
      weight: 0.15
    - against: base
      contribution: 4.79
      facet: open_source
      score: 96.4
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.98
  coverage:
    artifact_dirs: 38
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 12.8
    contract_governance: 31.8
    contract_quality: 74.6
    developer_ergonomics: 60.9
    discoverability: 66.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 96.4
  previous_composite: 52.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/crossplane/crossplane-2026-08-17T082555.png
security:
- kind: authentication
  name: Crossplane Authentication
  slug: crossplane-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Crossplane Domain Security
  slug: crossplane-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: crossplane-create-composite-resource-definition
  slug: crossplane-create-composite-resource-definition
  url: https://artifacts.apis.io/crossplane/skills/crossplane-create-composite-resource-definition.md
- name: crossplane-deploymentruntimeconfig-create
  slug: crossplane-deploymentruntimeconfig-create
  url: https://artifacts.apis.io/crossplane/skills/crossplane-deploymentruntimeconfig-create.md
- name: crossplane-install-function
  slug: crossplane-install-function
  url: https://artifacts.apis.io/crossplane/skills/crossplane-install-function.md
- name: crossplane-install-provider
  slug: crossplane-install-provider
  url: https://artifacts.apis.io/crossplane/skills/crossplane-install-provider.md
slug: crossplane
tags:
- Apache 2.0
- CNCF
- Cloud-Native
- COMPOSITION
- Control Plane
- Custom Resource Definitions
- Graduated
- Infrastructure as Code
- Kubernetes
- Multi-Cloud
- Open Source
- Platform Engineering
- Providers
website: https://www.crossplane.io/
---
