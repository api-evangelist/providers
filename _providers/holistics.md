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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Holistics Agentic Access
  operation_count: 13
  slug: holistics-agentic-access
  summary_line: 13 operations · 3 acting
api_count: 1
apis:
- baseURL: https://secure.holistics.io/api/v2
  baseurl_source: declared
  description: Execute data imports and transforms.
  name: Holistics Data Pipeline API
  slug: holistics-data-pipeline-api
- baseURL: https://secure.holistics.io/api/v2
  baseurl_source: declared
  description: Query the Holistics dataset semantic layer.
  name: Holistics Datasets API
  slug: holistics-datasets-api
- baseURL: https://secure.holistics.io/api/v2
  baseurl_source: declared
  description: Asynchronous report data export jobs.
  name: Holistics Export API
  slug: holistics-export-api
- baseURL: https://secure.holistics.io/api/v2
  baseurl_source: declared
  description: Poll ETL and export job status.
  name: Holistics Jobs API
  slug: holistics-jobs-api
- baseURL: https://secure.holistics.io/api/v2
  baseurl_source: declared
  description: Submit report queries and retrieve results.
  name: Holistics Reports API
  slug: holistics-reports-api
artifact_total: 19
collections:
- collection_type: open
  name: Holistics Data Pipeline API
  slug: open-holistics-data-pipeline-api
- collection_type: open
  name: Holistics Data Pipeline Datasets API
  slug: open-holistics-datasets-api
- collection_type: open
  name: Holistics Data Pipeline Export API
  slug: open-holistics-export-api
- collection_type: open
  name: Holistics Data Pipeline Jobs API
  slug: open-holistics-jobs-api
- collection_type: open
  name: Holistics Data Pipeline Reports API
  slug: open-holistics-reports-api
- collection_type: open
  name: Holistics API
  slug: open-holistics
common:
- group: other
  href: https://artifacts.apis.io/holistics/capabilities/holistics-capability-edges.yml
  title: Holistics Business Capability Map
  type: CapabilityMap
  url: capabilities/holistics-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/holistics/agentic-access/holistics-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/holistics-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/holistics/security/holistics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/holistics-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/holistics/authentication/holistics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/holistics-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/holistics
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/holistics
- group: company
  title: ''
  type: Website
  url: https://www.holistics.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs-v2.holistics.io/api
- group: commercial
  href: https://artifacts.apis.io/holistics/plans/holistics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/holistics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/holistics/rate-limits/holistics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/holistics-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/holistics/finops/holistics-finops.yml
  title: ''
  type: FinOps
  url: finops/holistics-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.holistics.io/blog/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/holistics/anfra
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/holistics/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/holistics/anfra-skills
created: '2026-06-20'
description: Holistics is a self-service business intelligence and analytics platform built around code-based data modeling (AML - Analytics Modeling Language), Git version control, and a SQL/dataset semantic layer. Its REST API lets teams query datasets and reports, export data to CSV/JSON/XLSX, trigger data imports and transforms, and poll ETL jobs, while a JWT-signed Embed API powers embedded, multi-tenant analytics inside customer applications.
finops:
- has_sources: true
  method: generated
  name: Holistics Finops
  primary_unit: ''
  service_category: Analytics and Business Intelligence
  slug: holistics-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/holistics.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp-apac.holistics.io over HTTP.
  name: Holistics MCP Server
  slug: holistics
modified: '2026-06-20'
name: Holistics
nav: Providers
network: true
overview: 'Holistics publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Data Pipeline API, Datasets API, Export API, and 2 more. Tagged areas include Business Intelligence, Analytics, Self-Service BI, Data Modeling, and Embedded Analytics.


  The Holistics catalog on APIs.io includes 1 Spectral governance ruleset.


  Holistics'' developer surface includes authentication, documentation, engineering blog, and 12 more developer resources.'
plans:
- name: Holistics Plans Pricing
  plan_count: 5
  slug: holistics-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 4
  name: Holistics Rate Limits
  slug: holistics-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Holistics API Rules
  rule_count: 65
  severity_counts:
    error: 61
    hint: 0
    info: 2
    warn: 2
  slug: holistics-rules
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.7
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 52.0
    developer_ergonomics: 37.7
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 30.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/holistics/holistics-2026-06-20T182813.png
security:
- kind: authentication
  name: Holistics Authentication
  slug: holistics-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Holistics Domain Security
  slug: holistics-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: holistics
tags:
- Business Intelligence
- Analytics
- Self-Service BI
- Data Modeling
- Embedded Analytics
website: https://www.holistics.io
---
