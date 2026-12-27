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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Timoni Agentic Access
  operation_count: 3
  slug: timoni-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://ghcr.io
  baseurl_source: declared
  description: OCI artifact operations for Timoni packages
  name: Timoni Artifacts API
  slug: timoni-artifacts-api
- baseURL: https://ghcr.io
  baseurl_source: declared
  description: Timoni module management and distribution
  name: Timoni Modules API
  slug: timoni-modules-api
artifact_total: 16
collections:
- collection_type: open
  name: Timoni Module Registry Artifacts API
  slug: open-timoni-artifacts-api
- collection_type: open
  name: Timoni Module Registry Artifacts Modules API
  slug: open-timoni-modules-api
- collection_type: open
  name: Timoni Module Registry API
  slug: open-timoni
common:
- group: other
  href: https://artifacts.apis.io/timoni/capabilities/timoni-capability-edges.yml
  title: Timoni Business Capability Map
  type: CapabilityMap
  url: capabilities/timoni-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/timoni/plans/timoni-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/timoni-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/timoni/rate-limits/timoni-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/timoni-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/timoni/finops/timoni-finops.yml
  title: ''
  type: FinOps
  url: finops/timoni-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/stefanprodan/timoni/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/stefanprodan/timoni/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/stefanprodan/timoni/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/stefanprodan/timoni/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/stefanprodan/timoni/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/stefanprodan/timoni/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/timoni/agentic-access/timoni-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/timoni-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/timoni/security/timoni-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/timoni-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/timoni/authentication/timoni-authentication.yml
  title: ''
  type: Authentication
  url: authentication/timoni-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://timoni.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://timoni.sh/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stefanprodan/timoni
- group: start
  title: ''
  type: GettingStarted
  url: https://timoni.sh/quickstart/
- group: other
  title: ''
  type: Concepts
  url: https://timoni.sh/concepts/
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/timoni/refs/heads/main/openapi/timoni-openapi.yml
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/timoni/refs/heads/main/json-schema/timoni-module-schema.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/timoni/refs/heads/main/json-ld/timoni-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/timoni/refs/heads/main/vocabulary/timoni-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/timoni/terms/timoni-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/timoni-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/timoni/data-license/timoni-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/timoni-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://timoni.sh/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://timoni.sh/.well-known/skills/index.json
created: '2026-03-26'
description: Timoni is a package manager for Kubernetes powered by CUE that provides a type-safe alternative to Helm charts. It enables software vendors to define complex application deployments packaged as Modules using CUE definitions, distributed as OCI artifacts in container registries with semantic versioning and cryptographic signing.
examples:
- key_count: 2
  name: Timoni List Module Tags Example
  slug: timoni-list-module-tags-example
finops:
- has_sources: false
  method: generated
  name: Timoni Finops
  primary_unit: request
  service_category: API
  slug: timoni-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/timoni.png
json_schemas:
- name: Timoni Module
  property_count: 10
  slug: timoni-module
json_structures:
- name: Timoni Module Structure
  property_count: 0
  slug: timoni-module-structure
jsonld:
- class_count: 33
  name: Timoni Context
  property_count: 1
  slug: timoni-context
layout: provider
modified: '2026-05-19'
name: Timoni
nav: Providers
network: true
overview: 'Timoni publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Artifacts API and Modules API. Tagged areas include Containers, Kubernetes, Package Manager, and CUE.


  The Timoni catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Timoni''s developer surface includes authentication, documentation, getting-started guide, and 23 more developer resources.'
plans:
- name: Timoni Plans Pricing
  plan_count: 3
  slug: timoni-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: Timoni Rate Limits
  slug: timoni-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Timoni — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: timoni-jsonschema-spectral-rules
score:
  band: developing
  composite: 44.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    - against: base
      contribution: 6.18
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 38.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.67
  coverage:
    artifact_dirs: 24
    catalog_earned: 54.7
    catalog_earned_first_party: 0.0
    catalog_gap: 60.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 62.6
    developer_ergonomics: 38.8
    discoverability: 64.3
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 44.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/timoni/timoni-2026-06-20T195403.png
security:
- kind: authentication
  name: Timoni Authentication
  slug: timoni-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Timoni Domain Security
  slug: timoni-domain-security
  summary_line: TLSv1.3 · HSTS
slug: timoni
tags:
- Containers
- Kubernetes
- Package Manager
- CUE
website: https://timoni.sh/
---
