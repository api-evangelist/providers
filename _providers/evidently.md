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
  score: 29.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Evidently AI Agentic Access
  operation_count: 26
  slug: evidently-agentic-access
  summary_line: 26 operations · 9 acting
api_count: 1
apis:
- baseURL: https://app.evidently.cloud
  baseurl_source: declared
  description: Manage project monitoring dashboards
  name: Evidently AI Dashboards API
  slug: evidently-dashboards-api
- baseURL: https://app.evidently.cloud
  baseurl_source: declared
  description: Manage Evidently projects — create, list, update, delete
  name: Evidently AI Projects API
  slug: evidently-projects-api
- baseURL: https://app.evidently.cloud
  baseurl_source: declared
  description: Service metadata and version information
  name: Evidently AI Service API
  slug: evidently-service-api
- baseURL: https://app.evidently.cloud
  baseurl_source: declared
  description: Upload and query evaluation snapshots (reports and test suites)
  name: Evidently AI Snapshots API
  slug: evidently-snapshots-api
artifact_total: 16
collections:
- collection_type: open
  name: Evidently Platform REST Dashboards API
  slug: open-evidently-dashboards-api
- collection_type: open
  name: Evidently Platform REST Dashboards Projects API
  slug: open-evidently-projects-api
- collection_type: open
  name: Evidently Platform REST Dashboards Service API
  slug: open-evidently-service-api
- collection_type: open
  name: Evidently Platform REST Dashboards Snapshots API
  slug: open-evidently-snapshots-api
common:
- group: other
  href: https://artifacts.apis.io/evidently/capabilities/evidently-capability-edges.yml
  title: Evidently AI Business Capability Map
  type: CapabilityMap
  url: capabilities/evidently-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/evidentlyai/evidently/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/evidentlyai/evidently/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/evidentlyai/evidently/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/evidentlyai/evidently/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/evidently/agentic-access/evidently-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/evidently-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/evidently/security/evidently-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evidently-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/evidently/authentication/evidently-authentication.yml
  title: ''
  type: Authentication
  url: authentication/evidently-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.evidentlyai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.evidentlyai.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/evidentlyai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/evidently-ai/
- group: company
  title: ''
  type: Blog
  url: https://www.evidentlyai.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.evidentlyai.com/pricing
- group: other
  title: ''
  type: X
  url: https://twitter.com/EvidentlyAI
- group: commercial
  href: https://artifacts.apis.io/evidently/plans/evidently-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/evidently-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/evidently/rate-limits/evidently-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/evidently-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/evidently/finops/evidently-finops.yml
  title: ''
  type: FinOps
  url: finops/evidently-finops.yml
- group: design
  href: https://artifacts.apis.io/evidently/vocabulary/evidently-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/evidently-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/evidently/json-ld/evidently-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/evidently-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/evidently/terms/evidently-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/evidently-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/evidently/data-license/evidently-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/evidently-data-license.yml
created: '2026-06-13'
description: Evidently AI is an open-source ML and LLM observability framework licensed under Apache 2.0 that enables teams to evaluate, test, and monitor AI-powered systems and data pipelines in production. The platform provides over 100 built-in metrics for tracking data drift, data quality, and model performance across both tabular data and generative AI workloads. Developers can integrate evaluations programmatically via the Python SDK or through the Evidently Platform REST API, which exposes endpoints for managing projects, uploading traces, running evaluations, and storing results. Evidently supports self-hosted deployments and previously offered Evidently Cloud (now discontinued as SaaS) so teams can run the full platform within their own infrastructure.
finops:
- has_sources: false
  method: generated
  name: Evidently AI Finops
  primary_unit: ''
  service_category: ''
  slug: evidently-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/evidently.png
jsonld:
- class_count: 0
  name: Evidently Context
  property_count: 35
  slug: evidently-context
layout: provider
modified: '2026-06-13'
name: Evidently AI
nav: Providers
network: true
overview: 'Evidently AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Dashboards API, Projects API, Service API, and 1 more. Tagged areas include ML Monitoring, LLM Observability, Data Drift, Model Performance, and AI Evaluation.


  The Evidently AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Evidently AI''s developer surface includes authentication, documentation, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: Evidently AI Plans Pricing
  plan_count: 3
  slug: evidently-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Evidently AI Rate Limits
  slug: evidently-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Evidently AI API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: evidently-rules
score:
  band: thin
  composite: 37.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.11
      facet: regulatory
      mean: 17.9
      score: 10.5
      weight: 0.15
    - against: base
      contribution: 1.2
      facet: open_source
      score: 50.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.37
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.0
    catalog_earned_first_party: 0.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 27.3
    contract_quality: 61.3
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 50.0
  previous_composite: 37.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/evidently/evidently-2026-06-20T180913.png
security:
- kind: authentication
  name: Evidently AI Authentication
  slug: evidently-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Evidently AI Domain Security
  slug: evidently-domain-security
  summary_line: TLSv1.3 · HSTS
slug: evidently
tags:
- ML Monitoring
- LLM Observability
- Data Drift
- Model Performance
- AI Evaluation
- Data Quality
- Open Source
- MLOps
- LLMOps
- Generative AI
website: https://www.evidentlyai.com/
---
