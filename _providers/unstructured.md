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
    agent_skills: partial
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
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Unstructured Agentic Access
  operation_count: 46
  slug: unstructured-agentic-access
  summary_line: 46 operations · 24 acting
api_count: 2
apis:
- baseURL: https://platform.unstructuredapp.io/api/v1
  baseurl_source: declared
  description: The channels API from Unstructured — 3 operation(s) for channels.
  name: Unstructured Channels API
  slug: unstructured-channels-api
- baseURL: https://platform.unstructuredapp.io/api/v1
  baseurl_source: declared
  description: The destinations API from Unstructured — 3 operation(s) for destinations.
  name: Unstructured Destinations API
  slug: unstructured-destinations-api
- baseURL: https://platform.unstructuredapp.io/api/v1
  baseurl_source: declared
  description: The general API from Unstructured — 1 operation(s) for general.
  name: Unstructured General API
  slug: unstructured-general-api
- baseURL: https://platform.unstructuredapp.io/api/v1
  baseurl_source: declared
  description: The jobs API from Unstructured — 6 operation(s) for jobs.
  name: Unstructured Jobs API
  slug: unstructured-jobs-api
- baseURL: https://platform.unstructuredapp.io/api/v1
  baseurl_source: declared
  description: The notifications API from Unstructured — 4 operation(s) for notifications.
  name: Unstructured Notifications API
  slug: unstructured-notifications-api
- baseURL: https://platform.unstructuredapp.io/api/v1
  baseurl_source: declared
  description: The sources API from Unstructured — 3 operation(s) for sources.
  name: Unstructured Sources API
  slug: unstructured-sources-api
- baseURL: https://platform.unstructuredapp.io/api/v1
  baseurl_source: declared
  description: The templates API from Unstructured — 2 operation(s) for templates.
  name: Unstructured Templates API
  slug: unstructured-templates-api
- baseURL: https://platform.unstructuredapp.io/api/v1
  baseurl_source: declared
  description: The workflow-channels API from Unstructured — 3 operation(s) for workflow-channels.
  name: Unstructured Workflow Channels API
  slug: unstructured-workflow-channels-api
- baseURL: https://platform.unstructuredapp.io/api/v1
  baseurl_source: declared
  description: The workflows API from Unstructured — 6 operation(s) for workflows.
  name: Unstructured Workflows API
  slug: unstructured-workflows-api
artifact_total: 29
collections:
- collection_type: open
  name: Unstructured Partition channels API
  slug: open-unstructured-channels-api
- collection_type: open
  name: Unstructured Partition channels destinations API
  slug: open-unstructured-destinations-api
- collection_type: open
  name: Unstructured Partition channels general API
  slug: open-unstructured-general-api
- collection_type: open
  name: Unstructured Partition channels jobs API
  slug: open-unstructured-jobs-api
- collection_type: open
  name: Unstructured Partition channels notifications API
  slug: open-unstructured-notifications-api
- collection_type: open
  name: Unstructured Partition channels sources API
  slug: open-unstructured-sources-api
- collection_type: open
  name: Unstructured Partition channels templates API
  slug: open-unstructured-templates-api
- collection_type: open
  name: Unstructured Partition channels workflow-channels API
  slug: open-unstructured-workflow-channels-api
- collection_type: open
  name: Unstructured Partition channels workflows API
  slug: open-unstructured-workflows-api
common:
- group: agent
  href: https://artifacts.apis.io/unstructured/agentic-access/unstructured-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unstructured-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/unstructured/security/unstructured-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/unstructured-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/unstructured/security/unstructured-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unstructured-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/unstructured/authentication/unstructured-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unstructured-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://unstructured.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.unstructured.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Unstructured-IO
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/unstructuredio/
- group: other
  title: ''
  type: X
  url: https://twitter.com/UnstructuredIO
- group: company
  title: ''
  type: Blog
  url: https://unstructured.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://unstructured.io/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://unstructuredio.trust.pagerduty.com/posts/dashboard
- group: build
  title: ''
  type: PythonSDK
  url: https://github.com/Unstructured-IO/unstructured-python-client
- group: build
  title: ''
  type: JavaScriptSDK
  url: https://github.com/Unstructured-IO/unstructured-js-client
- group: agent
  title: ''
  type: MCPServer
  url: https://github.com/Unstructured-IO/UNS-MCP
- group: commercial
  href: https://artifacts.apis.io/unstructured/plans/unstructured-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unstructured-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/unstructured/rate-limits/unstructured-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/unstructured-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/unstructured/finops/unstructured-finops.yml
  title: ''
  type: FinOps
  url: finops/unstructured-finops.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/unstructured/refs/heads/main/vocabulary/unstructured-vocabulary.yml
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/unstructured/refs/heads/main/json-schema/unstructured-schemas.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/unstructured/refs/heads/main/json-ld/unstructured-context.jsonld
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/unstructured-io/unstructured-foundation-marketplace
created: '2026-06-12'
description: Unstructured is a document parsing and pre-processing platform that provides a REST API for ingesting PDFs, HTML, DOCX, images, and more than 50 other file formats, transforming them into clean structured JSON chunks ready for RAG pipelines and LLM applications. The platform offers partitioning, enrichment, chunking, and embedding capabilities via both a SaaS serverless API and self-hosted deployments. Billing is calculated on a per-page basis, with a free tier of 15,000 pages, pay-as-you-go at $0.03 per page, and custom enterprise pricing. Unstructured also ships Python and JavaScript SDKs, an MCP server for AI agent workflows, and 40+ connectors for source and destination data systems including S3, Databricks, and vector databases.
finops:
- has_sources: false
  method: generated
  name: Unstructured Finops
  primary_unit: ''
  service_category: ''
  slug: unstructured-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/unstructured.png
json_schemas:
- name: Unstructured API Schemas
  property_count: 0
  slug: unstructured-schemas
jsonld:
- class_count: 4
  name: Unstructured Context
  property_count: 12
  slug: unstructured-context
layout: provider
mcp_servers:
- description: ''
  name: Unstructured MCP Server
  slug: uns-mcp
modified: '2026-06-12'
name: Unstructured
nav: Providers
network: true
overview: 'Unstructured publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Channels API, Destinations API, General API, and 6 more. Tagged areas include Document Processing, ETL, RAG, LLM, and PDF.


  The Unstructured catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Unstructured''s developer surface includes authentication, documentation, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: Unstructured Plans Pricing
  plan_count: 3
  slug: unstructured-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 2
  name: Unstructured Rate Limits
  slug: unstructured-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Unstructured — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: unstructured-jsonschema-spectral-rules
score:
  band: thin
  composite: 35.7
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
    base: 36.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.74
  coverage:
    artifact_dirs: 20
    catalog_earned: 53.3
    catalog_earned_first_party: 0.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 9.8
    contract_quality: 68.4
    developer_ergonomics: 29.5
    discoverability: 65.0
    operational_transparency: 9.5
  previous_composite: 35.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 88.9
      total: 9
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
screenshot: https://apis.io/screenshots/unstructured/unstructured-2026-06-20T200434.png
security:
- kind: authentication
  name: Unstructured Authentication
  slug: unstructured-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Unstructured Domain Security
  slug: unstructured-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Unstructured Trust Center
  slug: unstructured-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: unstructured
tags:
- Document Processing
- ETL
- RAG
- LLM
- PDF
- OCR
- Data Ingestion
- Chunking
- Embeddings
- Artificial Intelligence
website: https://unstructured.io
---
