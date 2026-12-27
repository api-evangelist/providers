---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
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
  score: 36.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 57
  human_in_the_loop: 0
  name: farmOS Agentic Access
  operation_count: 100
  slug: farmos-agentic-access
  summary_line: 100 operations · 57 acting
api_count: 1
apis:
- baseURL: https://{farmOS-host}/api
  baseurl_source: declared
  description: Physical or logical farm assets (land, animals, equipment, plants, etc.)
  name: farmOS Assets API
  slug: farmos-assets-api
- baseURL: https://{farmOS-host}/api
  baseurl_source: declared
  description: Farm activity records (activities, observations, inputs, harvests, etc.)
  name: farmOS Logs API
  slug: farmos-logs-api
- baseURL: https://{farmOS-host}/api
  baseurl_source: declared
  description: Farm planning records
  name: farmOS Plans API
  slug: farmos-plans-api
- baseURL: https://{farmOS-host}/api
  baseurl_source: declared
  description: Measurement quantities associated with logs
  name: farmOS Quantities API
  slug: farmos-quantities-api
- baseURL: https://{farmOS-host}/api
  baseurl_source: declared
  description: Server metadata and available resource types
  name: farmOS Server Info API
  slug: farmos-server-info-api
- baseURL: https://{farmOS-host}/api
  baseurl_source: declared
  description: Taxonomy term resources (categories, types, units)
  name: farmOS Taxonomy API
  slug: farmos-taxonomy-api
artifact_total: 46
collections:
- collection_type: open
  name: 'farmOS JSON: Assets API'
  slug: open-farmos-assets-api
- collection_type: open
  name: 'farmOS JSON: Assets Logs API'
  slug: open-farmos-logs-api
- collection_type: open
  name: 'farmOS JSON: Assets Plans API'
  slug: open-farmos-plans-api
- collection_type: open
  name: 'farmOS JSON: Assets Quantities API'
  slug: open-farmos-quantities-api
- collection_type: open
  name: 'farmOS JSON: Assets Server Info API'
  slug: open-farmos-server-info-api
- collection_type: open
  name: 'farmOS JSON: Assets Taxonomy API'
  slug: open-farmos-taxonomy-api
common:
- group: other
  href: https://artifacts.apis.io/farmos/overlays/farmos-assets-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/farmos-assets-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/farmos/capabilities/farmos-capability-edges.yml
  title: farmOS Business Capability Map
  type: CapabilityMap
  url: capabilities/farmos-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/farmos/rules/farmos-rules.yml
  title: ''
  type: Spectral
  url: rules/farmos-rules.yml
- group: design
  href: https://artifacts.apis.io/farmos/rules/farmos-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/farmos-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/farmos/json-ld/farmos-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/farmos-context.jsonld
- group: design
  href: https://artifacts.apis.io/farmos/vocabulary/farmos-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/farmos-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/farmos/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/farmos/data-model/farmos-data-model.yml
  title: ''
  type: DataModel
  url: data-model/farmos-data-model.yml
- group: design
  href: https://artifacts.apis.io/farmos/errors/farmos-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/farmos-problem-types.yml
- group: design
  href: https://artifacts.apis.io/farmos/conformance/farmos-conformance.yml
  title: ''
  type: Conformance
  url: conformance/farmos-conformance.yml
- group: other
  href: https://artifacts.apis.io/farmos/hosts/farmos-hosts.yml
  title: ''
  type: Hosts
  url: hosts/farmos-hosts.yml
- group: other
  href: https://artifacts.apis.io/farmos/vendors/farmos-vendors.yml
  title: ''
  type: Vendors
  url: vendors/farmos-vendors.yml
- group: build
  href: https://artifacts.apis.io/farmos/packages/farmos-packages.yml
  title: ''
  type: SDKs
  url: packages/farmos-packages.yml
- group: build
  href: https://artifacts.apis.io/farmos/packages/farmos-packages.yml
  title: ''
  type: Packages
  url: packages/farmos-packages.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/farmOS/farmOS/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/farmOS/farmOS/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/farmOS/farmOS/blob/4.x/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/farmOS/.github/blob/main/CONTRIBUTING.md
- group: commercial
  title: GPL-2.0
  type: License
  url: https://github.com/farmOS/farmOS/blob/4.x/LICENSE
- group: agent
  href: https://artifacts.apis.io/farmos/agentic-access/farmos-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/farmos-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/farmos/security/farmos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/farmos-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/farmos/authentication/farmos-authentication.yml
  title: ''
  type: Authentication
  url: authentication/farmos-authentication.yml
- group: auth
  href: https://artifacts.apis.io/farmos/scopes/farmos-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/farmos-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://farmos.org/
- group: docs
  title: ''
  type: Documentation
  url: https://farmos.org/development/api/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/farmOS
- group: company
  title: ''
  type: Blog
  url: https://farmos.org/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://farmier.com/pricing/
- group: other
  title: ''
  type: X
  url: https://twitter.com/farmOSorg
- group: operate
  title: ''
  type: Forums
  url: https://farmos.discourse.group/
- group: other
  title: ''
  type: OpenCollective
  url: https://opencollective.com/farmos
- group: build
  title: ''
  type: JavaScriptSDK
  url: https://github.com/farmOS/farmOS.js
- group: build
  title: ''
  type: PythonSDK
  url: https://github.com/farmOS/farmOS.py
- group: commercial
  href: https://artifacts.apis.io/farmos/plans/farmos-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/farmos-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/farmos/rate-limits/farmos-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/farmos-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/farmos/finops/farmos-finops.yml
  title: ''
  type: FinOps
  url: finops/farmos-finops.yml
coverage:
  checked: '2026-12-02'
  detail: farmOS documents its self-hosted JSON:API at farmos.org/development/api but publishes no OpenAPI of its own, and no agri-environmental stewardship surface exists in its docs or GitHub org.
  evidence:
  - status: 200
    url: https://farmos.org/development/api/
  - status: 200
    url: https://farmos.org/model/type/plan/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-13'
description: farmOS is a web-based application for farm management, planning, and record keeping. Developed by a community of farmers, developers, researchers, and organizations, it provides a standard platform for agricultural data collection and management. Built on Drupal, it is modular, extensible, and secure, free and open source under the GNU GPL. The site offers hosting guides, contribution information, community forums, and a newsletter, reflecting its open‑source ethos and active community.
examples:
- key_count: 4
  name: farmOS Create Animal Asset Example
  slug: farmos-create-animal-asset-example
- key_count: 4
  name: farmOS Create Harvest Log Example
  slug: farmos-create-harvest-log-example
- key_count: 4
  name: farmOS List Assets With Filter Example
  slug: farmos-list-assets-with-filter-example
finops:
- has_sources: false
  method: generated
  name: farmOS Finops
  primary_unit: ''
  service_category: ''
  slug: farmos-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/farmos.png
json_schemas:
- name: AssetCollection
  property_count: 4
  slug: farmos-asset-collection
- name: AssetRequest
  property_count: 1
  slug: farmos-asset-request
- name: AssetResponse
  property_count: 3
  slug: farmos-asset-response
- name: farmOS Asset
  property_count: 3
  slug: farmos-asset
- name: LogCollection
  property_count: 4
  slug: farmos-log-collection
- name: LogRequest
  property_count: 1
  slug: farmos-log-request
- name: LogResponse
  property_count: 3
  slug: farmos-log-response
- name: farmOS Log
  property_count: 3
  slug: farmos-log
- name: PlanCollection
  property_count: 3
  slug: farmos-plan-collection
- name: PlanRequest
  property_count: 1
  slug: farmos-plan-request
- name: PlanResponse
  property_count: 2
  slug: farmos-plan-response
- name: QuantityCollection
  property_count: 3
  slug: farmos-quantity-collection
- name: QuantityRequest
  property_count: 1
  slug: farmos-quantity-request
- name: QuantityResponse
  property_count: 2
  slug: farmos-quantity-response
- name: farmOS Quantity
  property_count: 1
  slug: farmos-quantity
- name: ServerInfo
  property_count: 1
  slug: farmos-server-info
- name: TaxonomyCollection
  property_count: 3
  slug: farmos-taxonomy-collection
jsonld:
- class_count: 41
  name: Farmos Context
  property_count: 30
  slug: farmos-context
layout: provider
modified: '2026-06-13'
name: farmOS
nav: Providers
network: true
overview: 'farmOS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Assets API, Logs API, Plans API, and 3 more. Tagged areas include Agriculture, Farm Management, Open Source, JSON:API, and Recordkeeping.


  The farmOS catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  farmOS''s developer surface includes authentication, documentation, engineering blog, pricing, and 32 more developer resources.'
plans:
- name: farmOS Plans Pricing
  plan_count: 4
  slug: farmos-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 2
  name: farmOS Rate Limits
  slug: farmos-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: farmOS — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: farmos-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: farmOS API Rules
  rule_count: 64
  severity_counts:
    error: 59
    hint: 0
    info: 2
    warn: 3
  slug: farmos-rules
scopes:
- name: farmOS Scopes
  scope_count: 3
  slug: farmos-scopes
  summary_line: 3 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 43.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: base
      contribution: 2.41
      facet: open_source
      score: 65.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.57
  coverage:
    artifact_dirs: 32
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 72.9
    developer_ergonomics: 36.6
    discoverability: 66.1
    operational_transparency: 23.8
  open_source:
    applies: true
    score: 65.0
  previous_composite: 43.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/farmos/farmos-2026-06-20T181044.png
security:
- kind: authentication
  name: farmOS Authentication
  slug: farmos-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: farmOS Domain Security
  slug: farmos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: farmos-create-animal-asset
  slug: farmos-create-animal-asset
  url: https://artifacts.apis.io/farmos/skills/farmos-create-animal-asset.md
- name: farmos-log-activity-create-and-retrieve
  slug: farmos-log-activity-create-and-retrieve
  url: https://artifacts.apis.io/farmos/skills/farmos-log-activity-create-and-retrieve.md
- name: farmos-manage-standard-quantities
  slug: farmos-manage-standard-quantities
  url: https://artifacts.apis.io/farmos/skills/farmos-manage-standard-quantities.md
- name: farmos-plan-management
  slug: farmos-plan-management
  url: https://artifacts.apis.io/farmos/skills/farmos-plan-management.md
slug: farmos
tags:
- Agriculture
- Farm Management
- Open Source
- JSON:API
- Recordkeeping
- Self-Hosted
- Drupal
website: https://farmos.org/
---
