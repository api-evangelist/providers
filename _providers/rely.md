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
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Rely.io Agentic Access
  operation_count: 23
  slug: rely-agentic-access
  summary_line: 23 operations · 14 acting
api_count: 1
apis:
- baseURL: https://api.rely.io
  baseurl_source: declared
  description: Manage automation rules that trigger workflows based on catalog entity changes or external events via plugin integrations.
  name: Rely.io Automations API
  slug: rely-automations-api
- baseURL: https://api.rely.io
  baseurl_source: declared
  description: Manage blueprint schemas that define the structure and attributes of catalog entities such as services, teams, and resources.
  name: Rely.io Blueprints API
  slug: rely-blueprints-api
- baseURL: https://api.rely.io
  baseurl_source: declared
  description: Manage catalog entity instances — the individual services, teams, deployments, and resources tracked in the software catalog.
  name: Rely.io Entities API
  slug: rely-entities-api
- baseURL: https://api.rely.io
  baseurl_source: declared
  description: Define and manage engineering scorecards that track adoption of standards and production readiness across services.
  name: Rely.io Scorecards API
  slug: rely-scorecards-api
- baseURL: https://api.rely.io
  baseurl_source: declared
  description: Configure developer self-service actions that automate infrastructure provisioning, service scaffolding, and deployment workflows.
  name: Rely.io Self-Service Actions API
  slug: rely-self-service-actions-api
- baseURL: https://api.rely.io
  baseurl_source: declared
  description: Manage user accounts and invitations in the organization.
  name: Rely.io Users API
  slug: rely-users-api
artifact_total: 27
collections:
- collection_type: open
  name: Rely.io Public Automations API
  slug: open-rely-automations-api
- collection_type: open
  name: Rely.io Public Automations Blueprints API
  slug: open-rely-blueprints-api
- collection_type: open
  name: Rely.io Public Automations Entities API
  slug: open-rely-entities-api
- collection_type: open
  name: Rely.io Public Automations Scorecards API
  slug: open-rely-scorecards-api
- collection_type: open
  name: Rely.io Public Automations Self-Service Actions API
  slug: open-rely-self-service-actions-api
- collection_type: open
  name: Rely.io Public Automations Users API
  slug: open-rely-users-api
- collection_type: open
  name: Rely.io Public API
  slug: open-rely
common:
- group: commercial
  href: https://artifacts.apis.io/rely/plans/rely-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rely-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rely/rate-limits/rely-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rely-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rely/finops/rely-finops.yml
  title: ''
  type: FinOps
  url: finops/rely-finops.yml
- group: other
  href: https://artifacts.apis.io/rely/capabilities/rely-capability-edges.yml
  title: Rely.io Business Capability Map
  type: CapabilityMap
  url: capabilities/rely-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rely/agentic-access/rely-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rely-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rely/security/rely-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rely-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rely/authentication/rely-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rely-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.rely.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rely.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Rely-io
- group: build
  title: ''
  type: GitHub SDK
  url: https://github.com/Rely-io/galaxy-oss
- group: start
  title: ''
  type: Signup
  url: https://app.rely.io/register
- group: start
  title: ''
  type: Demo
  url: https://demo.rely.io
- group: operate
  title: ''
  type: Support
  url: mailto:support@rely.io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rely-io
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.rely.io/llms.txt
created: '2026-03-27'
description: Rely.io is an internal developer portal that aggregates engineering data, provides software catalogs with blueprints and entities, engineering scorecards, self-service developer actions, and workflow automation for platform engineering teams. The platform integrates with CI/CD pipelines, incident management, observability, and cloud providers to create a centralized service catalog with real-time data. Rely.io's Public REST API provides full CRUD access to blueprints, entities, scorecards, self-service actions, and automations using Bearer token authentication.
examples:
- key_count: 2
  name: Rely.io Create Entity Example
  slug: rely-create-entity-example
- key_count: 2
  name: Rely.io List Blueprints Example
  slug: rely-list-blueprints-example
finops:
- has_sources: false
  method: generated
  name: Rely.io Finops
  primary_unit: request
  service_category: API
  slug: rely-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rely.png
json_schemas:
- name: Rely.io Blueprint
  property_count: 7
  slug: rely-blueprint
- name: Rely.io Entity
  property_count: 7
  slug: rely-entity
json_structures:
- name: Rely.io Blueprint Structure
  property_count: 0
  slug: rely-blueprint-structure
jsonld:
- class_count: 7
  name: Rely Context
  property_count: 13
  slug: rely-context
layout: provider
modified: '2026-05-19'
name: Rely.io
nav: Providers
network: true
overview: 'Rely.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Automations API, Blueprints API, Entities API, and 3 more. Tagged areas include Developer Experience, Internal Developer Portal, Platform Engineering, Software Catalog, and Service Catalog.


  The Rely.io catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Rely.io''s developer surface includes authentication, documentation, signup flow, support, and 12 more developer resources.'
plans:
- name: Rely.io Plans Pricing
  plan_count: 3
  slug: rely-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: Rely.io Rate Limits
  slug: rely-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Rely.io — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: rely-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 10
  extends: []
  name: Rely.io API Rules
  rule_count: 10
  severity_counts:
    error: 6
    hint: 0
    info: 0
    warn: 4
  slug: rely-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.34
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.3
    catalog_earned_first_party: 0.0
    catalog_gap: 57.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 9.8
    contract_quality: 66.9
    developer_ergonomics: 25.6
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 34.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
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
    score: 0.0
screenshot: https://apis.io/screenshots/rely/rely-2026-06-20T192840.png
security:
- kind: authentication
  name: Rely.io Authentication
  slug: rely-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Rely.io Domain Security
  slug: rely-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: rely
tags:
- Developer Experience
- Internal Developer Portal
- Platform Engineering
- Software Catalog
- Service Catalog
- Engineering Scorecards
- Developer Portal
website: https://www.rely.io
---
