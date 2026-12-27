---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 32.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Coalesce Agentic Access
  operation_count: 41
  slug: coalesce-agentic-access
  summary_line: 41 operations · 21 acting
api_count: 1
apis:
- baseURL: https://app.coalescesoftware.io/api/v1
  baseurl_source: declared
  description: Manage Coalesce deployment environments
  name: Coalesce Environments API
  slug: coalesce-environments-api
- baseURL: https://app.coalescesoftware.io/api/v1
  baseurl_source: declared
  description: Manage Git account integrations
  name: Coalesce Git Accounts API
  slug: coalesce-git-accounts-api
- baseURL: https://app.coalescesoftware.io/api/v1
  baseurl_source: declared
  description: Manage environment and workspace nodes
  name: Coalesce Nodes API
  slug: coalesce-nodes-api
- baseURL: https://app.coalescesoftware.io/api/v1
  baseurl_source: declared
  description: Manage Coalesce projects
  name: Coalesce Projects API
  slug: coalesce-projects-api
- baseURL: https://app.coalescesoftware.io/api/v1
  baseurl_source: declared
  description: List and inspect pipeline run records
  name: Coalesce Runs API
  slug: coalesce-runs-api
- baseURL: https://app.coalescesoftware.io/api/v1
  baseurl_source: declared
  description: Manage organization users and roles
  name: Coalesce Users API
  slug: coalesce-users-api
artifact_total: 27
collections:
- collection_type: open
  name: Coalesce Environments API
  slug: open-coalesce-environments-api
- collection_type: open
  name: Coalesce Environments Git Accounts API
  slug: open-coalesce-git-accounts-api
- collection_type: open
  name: Coalesce Environments Nodes API
  slug: open-coalesce-nodes-api
- collection_type: open
  name: Coalesce Environments Projects API
  slug: open-coalesce-projects-api
- collection_type: open
  name: Coalesce Environments Runs API
  slug: open-coalesce-runs-api
- collection_type: open
  name: Coalesce Environments Scheduler API
  slug: open-coalesce-scheduler-api
- collection_type: open
  name: Coalesce Environments Users API
  slug: open-coalesce-users-api
common:
- group: other
  href: https://artifacts.apis.io/coalesce/capabilities/coalesce-capability-edges.yml
  title: Coalesce Business Capability Map
  type: CapabilityMap
  url: capabilities/coalesce-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/coalesce/agentic-access/coalesce-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coalesce-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/coalesce/security/coalesce-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/coalesce-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/coalesce/security/coalesce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coalesce-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/coalesce/authentication/coalesce-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coalesce-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://coalesce.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.coalesce.io/docs
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/coalesceio
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Coalesce-Software-Inc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/coalesceio
- group: company
  title: ''
  type: Blog
  url: https://coalesce.io/resources/
- group: commercial
  title: ''
  type: Pricing
  url: https://coalesce.io/product/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.coalesce.io/
- group: other
  title: ''
  type: X
  url: https://x.com/coalesceIO
- group: commercial
  href: https://artifacts.apis.io/coalesce/plans/coalesce-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coalesce-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/coalesce/rate-limits/coalesce-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coalesce-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coalesce/finops/coalesce-finops.yml
  title: ''
  type: FinOps
  url: finops/coalesce-finops.yml
- group: other
  href: https://artifacts.apis.io/coalesce/compliance/coalesce-compliance.yml
  title: ''
  type: Attestations
  url: compliance/coalesce-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/coalesce-software-inc/coalesce-platform-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/coalesce-software-inc/coalesce-local-vscode
created: '2026-06-13'
description: Coalesce is a unified data transformation platform built for Snowflake that combines transformation, cataloging, and quality monitoring into a single operating layer. It provides REST APIs for managing projects, environments, nodes, deployments, runs, and column-level documentation in data warehouse pipelines, enabling teams to automate runs, query metadata, and integrate Coalesce into CI/CD workflows.
examples:
- key_count: 4
  name: List Environments
  slug: list-environments
- key_count: 4
  name: Start Run
  slug: start-run
finops:
- has_sources: false
  method: generated
  name: Coalesce Finops
  primary_unit: ''
  service_category: ''
  slug: coalesce-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coalesce.png
json_schemas:
- name: Environment
  property_count: 6
  slug: environment
- name: Node
  property_count: 7
  slug: node
- name: Run
  property_count: 5
  slug: run
jsonld:
- class_count: 30
  name: Coalesce Context
  property_count: 4
  slug: coalesce-context
layout: provider
modified: '2026-06-13'
name: Coalesce
nav: Providers
network: true
overview: 'Coalesce publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Environments API, Git Accounts API, Nodes API, and 3 more. Tagged areas include Data Transformation, Snowflake, Data Pipeline, Data Catalog, and Data Quality.


  The Coalesce catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Coalesce''s developer surface includes authentication, documentation, engineering blog, pricing, and 16 more developer resources.'
plans:
- name: Coalesce Plans Pricing
  plan_count: 3
  slug: coalesce-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Coalesce Rate Limits
  slug: coalesce-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Coalesce — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: coalesce-jsonschema-spectral-rules
score:
  band: developing
  composite: 40.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.61
  coverage:
    artifact_dirs: 21
    catalog_earned: 51.3
    catalog_earned_first_party: 0.0
    catalog_gap: 63.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 9.8
    contract_quality: 76.3
    developer_ergonomics: 29.5
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 40.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/coalesce/coalesce-2026-06-20T174640.png
security:
- kind: authentication
  name: Coalesce Authentication
  slug: coalesce-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Coalesce Domain Security
  slug: coalesce-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Coalesce Trust Center
  slug: coalesce-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: coalesce
tags:
- Data Transformation
- Snowflake
- Data Pipeline
- Data Catalog
- Data Quality
- Analytics
- Artificial Intelligence
website: https://coalesce.io
---
