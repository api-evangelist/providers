---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Porter Agentic Access
  operation_count: 19
  slug: porter-agentic-access
  summary_line: 19 operations · 8 acting
api_count: 1
apis:
- description: Extension interface for building and using mixins, which are the building blocks for authoring Porter bundles. Mixins provide pre-built integrations for interacting with tools and services such as Kub
  name: Porter Mixins API
  slug: porter-mixins-api
- description: Plugin interface that allows extending Porter's core functionality, such as storing installation data, credential sets, and parameter sets in external systems like cloud storage instead of the local f
  name: Porter Plugins API
  slug: porter-plugins-api
- baseURL: http://localhost:3000
  baseurl_source: spec
  description: Operations for searching, inspecting, and managing CNAB bundles published to OCI registries.
  name: Porter Bundles API
  slug: porter-bundles-api
- baseURL: http://localhost:3000
  baseurl_source: spec
  description: Operations for managing credential sets that supply secret values to bundle executions.
  name: Porter CredentialSets API
  slug: porter-credentialsets-api
- baseURL: http://localhost:3000
  baseurl_source: spec
  description: Operations for managing bundle installations, including install, upgrade, invoke, and uninstall lifecycle actions.
  name: Porter Installations API
  slug: porter-installations-api
- baseURL: http://localhost:3000
  baseurl_source: spec
  description: Operations for managing parameter sets that supply configuration values to bundle executions.
  name: Porter ParameterSets API
  slug: porter-parametersets-api
- baseURL: http://localhost:3000
  baseurl_source: spec
  description: Operations for querying the history of bundle action executions and their outputs.
  name: Porter Runs API
  slug: porter-runs-api
artifact_total: 22
collections:
- collection_type: open
  name: Porter Bundle API
  slug: open-porter-bundle
- collection_type: open
  name: Porter Bundle Bundles API
  slug: open-porter-bundles-api
- collection_type: open
  name: Porter Bundle Bundles CredentialSets API
  slug: open-porter-credentialsets-api
- collection_type: open
  name: Porter Bundle Bundles Installations API
  slug: open-porter-installations-api
- collection_type: open
  name: Porter Bundle Bundles ParameterSets API
  slug: open-porter-parametersets-api
- collection_type: open
  name: Porter Bundle Bundles Runs API
  slug: open-porter-runs-api
common:
- group: commercial
  href: https://artifacts.apis.io/porter/plans/porter-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/porter-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/porter/rate-limits/porter-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/porter-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/porter/finops/porter-finops.yml
  title: ''
  type: FinOps
  url: finops/porter-finops.yml
- group: other
  href: https://artifacts.apis.io/porter/capabilities/porter-capability-edges.yml
  title: Porter Business Capability Map
  type: CapabilityMap
  url: capabilities/porter-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/getporter/porter/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/getporter/porter/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/getporter/porter/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/getporter/porter/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/getporter/porter/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/getporter/porter/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/porter/agentic-access/porter-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/porter-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/porter/security/porter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/porter-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/porter/authentication/porter-authentication.yml
  title: ''
  type: Authentication
  url: authentication/porter-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/porterrun
- group: company
  title: ''
  type: Website
  url: https://porter.sh/
- group: design
  href: https://artifacts.apis.io/porter/json-ld/porter-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/porter-context.jsonld
- group: docs
  href: https://artifacts.apis.io/porter/json-schema/porter-manifest-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/porter-manifest-schema.json
- group: docs
  title: ''
  type: Documentation
  url: https://porter.sh/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://porter.sh/docs/learn/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getporter
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/getporter/porter
- group: operate
  title: ''
  type: Community
  url: https://porter.sh/community/
- group: build
  title: ''
  type: Integrations
  url: https://porter.sh/docs/integrations/
- group: company
  title: ''
  type: Blog
  url: https://porter.sh/blog/index.xml
- group: commercial
  href: https://artifacts.apis.io/porter/terms/porter-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/porter-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/porter/data-license/porter-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/porter-data-license.yml
created: '2025'
description: A package manager for Kubernetes that uses Cloud Native Application Bundles (CNAB) to package and deploy applications along with their dependencies and configuration.
finops:
- has_sources: true
  method: generated
  name: Porter Finops
  primary_unit: ''
  service_category: DevOps Tooling
  slug: porter-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/porter.png
json_schemas:
- name: Porter Bundle Manifest
  property_count: 23
  slug: porter-manifest
jsonld:
- class_count: 0
  name: Porter Context
  property_count: 9
  slug: porter-context
layout: provider
modified: '2026-05-19'
name: Porter
nav: Providers
network: true
overview: 'Porter publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Bundles API, CredentialSets API, Installations API, and 4 more. Tagged areas include Cloud-Native, CNAB, DevOps, Kubernetes, and Package Manager.


  The Porter catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Porter''s developer surface includes authentication, documentation, getting-started guide, engineering blog, and 22 more developer resources.'
plans:
- name: Porter Plans Pricing
  plan_count: 1
  slug: porter-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 1
  name: Porter Rate Limits
  slug: porter-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Porter — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: porter-jsonschema-spectral-rules
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 15.1
      score: 18.0
      weight: 0.15
    - against: base
      contribution: 6.19
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.01
  coverage:
    artifact_dirs: 23
    catalog_earned: 44.7
    catalog_earned_first_party: 0.0
    catalog_gap: 70.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 9.8
    contract_quality: 65.4
    developer_ergonomics: 46.5
    discoverability: 48.2
    operational_transparency: 33.3
  open_source:
    applies: true
    score: 100.0
  previous_composite: 44.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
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
screenshot: https://apis.io/screenshots/porter/porter-2026-06-20T191932.png
security:
- kind: authentication
  name: Porter Authentication
  slug: porter-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Porter Domain Security
  slug: porter-domain-security
  summary_line: TLSv1.3 · HSTS
slug: porter
tags:
- Cloud-Native
- CNAB
- DevOps
- Kubernetes
- Package Manager
website: https://porter.sh/
---
