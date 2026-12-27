---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    mcp_server: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Nixtla Agentic Access
  operation_count: 10
  slug: nixtla-agentic-access
  summary_line: 10 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.nixtla.io
  baseurl_source: declared
  description: The Anomaly Detection API from Nixtla — 1 operation(s) for anomaly detection.
  name: Nixtla Anomaly Detection API
  phrasing_intents:
  - id: v2_anomaly_detection_v2_anomaly_detection_post
    intent: Detect anomalies in multiple time series
    question: Can I detect anomalies across many time series at once?
  phrasing_ops: 1
  slug: nixtla-anomaly-detection-api
- baseURL: https://api.nixtla.io
  baseurl_source: declared
  description: The Cross Validation API from Nixtla — 1 operation(s) for cross validation.
  name: Nixtla Cross Validation API
  phrasing_intents:
  - id: v2_cross_validation_v2_cross_validation_post
    intent: Cross-validate forecasts across series
    question: How do I cross-validate a multi-series forecast with a given horizon?
  phrasing_ops: 1
  slug: nixtla-cross-validation-api
- baseURL: https://api.nixtla.io
  baseurl_source: declared
  description: The excluded API from Nixtla — 1 operation(s) for excluded.
  name: Nixtla Excluded API
  phrasing_intents:
  - id: get_model_params_model_params_get
    intent: Get TimeGPT model parameters
    question: What hyperparameters does TimeGPT accept for a given frequency?
  phrasing_ops: 1
  slug: nixtla-excluded-api
- baseURL: https://api.nixtla.io
  baseurl_source: declared
  description: The Finetune API from Nixtla — 1 operation(s) for finetune.
  name: Nixtla Finetune API
  phrasing_intents:
  - id: v2_finetune_v2_finetune_post
    intent: Fine-tune a large time series model
    question: How do I train a large time model on my own multivariate time series?
  phrasing_ops: 1
  slug: nixtla-finetune-api
- baseURL: https://api.nixtla.io
  baseurl_source: declared
  description: The Finetuned Models API from Nixtla — 2 operation(s) for finetuned models.
  name: Nixtla Finetuned Models API
  phrasing_intents:
  - id: v2_finetuned_models_v2_finetuned_models_get
    intent: List my fine-tuned models
    question: Which fine-tuned models have I saved for forecasting?
  - id: v2_finetuned_model_v2_finetuned_models__finetuned_model_id__get
    intent: Get a fine-tuned model's metadata
    question: What metadata is stored for one of my fine-tuned models?
  - id: v2_finetuned_models_delete_v2_finetuned_models__finetuned_model_id__delete
    intent: Delete a fine-tuned model
    question: How do I delete a forecast model I no longer need?
  phrasing_ops: 3
  slug: nixtla-finetuned-models-api
- baseURL: https://api.nixtla.io
  baseurl_source: declared
  description: The Forecast API from Nixtla — 1 operation(s) for forecast.
  name: Nixtla Forecast API
  phrasing_intents:
  - id: v2_forecast_v2_forecast_post
    intent: Forecast many time series at once
    question: How do I forecast several time series together from a single request?
  phrasing_ops: 1
  slug: nixtla-forecast-api
- baseURL: https://api.nixtla.io
  baseurl_source: declared
  description: The Online Anomaly Detection API from Nixtla — 1 operation(s) for online anomaly detection.
  name: Nixtla Online Anomaly Detection API
  phrasing_intents:
  - id: v2_online_anomaly_detection_v2_online_anomaly_detection_post
    intent: Detect anomalies in a time series
    question: Can I detect anomalies in a multivariate time series with cross-validation?
  phrasing_ops: 1
  slug: nixtla-online-anomaly-detection-api
- baseURL: https://api.nixtla.io
  baseurl_source: declared
  description: The Validate Api Key API from Nixtla — 1 operation(s) for validate api key.
  name: Nixtla Validate Api Key API
  phrasing_intents:
  - id: validate_api_key_validate_api_key_get
    intent: Check that my API key works
    question: Is my Nixtla API key valid?
  phrasing_ops: 1
  slug: nixtla-validate-api-key-api
artifact_total: 27
collections:
- collection_type: open
  name: Nixtla Forecast Anomaly Detection API
  slug: open-nixtla-anomaly-detection-api
- collection_type: open
  name: Nixtla Forecast Anomaly Detection Cross Validation API
  slug: open-nixtla-cross-validation-api
- collection_type: open
  name: Nixtla Forecast Anomaly Detection excluded API
  slug: open-nixtla-excluded-api
- collection_type: open
  name: Nixtla Forecast Anomaly Detection Finetune API
  slug: open-nixtla-finetune-api
- collection_type: open
  name: Nixtla Forecast Anomaly Detection Finetuned Models API
  slug: open-nixtla-finetuned-models-api
- collection_type: open
  name: Nixtla Anomaly Detection Forecast API
  slug: open-nixtla-forecast-api
- collection_type: open
  name: Nixtla Forecast Anomaly Detection Online Anomaly Detection API
  slug: open-nixtla-online-anomaly-detection-api
- collection_type: open
  name: Nixtla Forecast Anomaly Detection Validate Api Key API
  slug: open-nixtla-validate-api-key-api
common:
- group: commercial
  href: https://artifacts.apis.io/nixtla/plans/nixtla-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nixtla-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/nixtla/capabilities/nixtla-capability-edges.yml
  title: Nixtla Business Capability Map
  type: CapabilityMap
  url: capabilities/nixtla-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/nixtla/overlays/nixtla-forecast-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nixtla-forecast-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.nixtla.io/docs
- group: docs
  title: ''
  type: Documentation
  url: https://www.nixtla.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.nixtla.io/docs/api-reference/foundational-time-series-model-multi-series
- group: start
  title: ''
  type: GettingStarted
  url: https://www.nixtla.io/docs/forecasting/timegpt_quickstart
- group: build
  href: https://artifacts.apis.io/nixtla/packages/nixtla-packages.yml
  title: ''
  type: SDKs
  url: packages/nixtla-packages.yml
- group: build
  href: https://artifacts.apis.io/nixtla/packages/nixtla-packages.yml
  title: ''
  type: Packages
  url: packages/nixtla-packages.yml
- group: auth
  href: https://artifacts.apis.io/nixtla/authentication/nixtla-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nixtla-authentication.yml
- group: design
  href: https://artifacts.apis.io/nixtla/conventions/nixtla-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nixtla-conventions.yml
- group: design
  href: https://artifacts.apis.io/nixtla/errors/nixtla-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nixtla-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nixtla/data-model/nixtla-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nixtla-data-model.yml
- group: design
  href: https://artifacts.apis.io/nixtla/lifecycle/nixtla-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nixtla-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nixtla.io/
- group: operate
  href: https://artifacts.apis.io/nixtla/changelog/nixtla-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nixtla-changelog.yml
- group: agent
  href: https://artifacts.apis.io/nixtla/mcp/nixtla-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nixtla-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nixtla/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/nixtla/agentic-access/nixtla-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nixtla-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/nixtla/llms/nixtla-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nixtla-llms.txt
- group: design
  href: https://artifacts.apis.io/nixtla/conformance/nixtla-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nixtla-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.nixtla.io/
- group: auth
  href: https://artifacts.apis.io/nixtla/security/nixtla-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nixtla-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nixtla/security/nixtla-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nixtla-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Nixtla
- group: company
  title: ''
  type: Blog
  url: https://www.nixtla.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nixtla.io/docs/introduction/timegpt_subscription_plans
- group: start
  title: ''
  type: SignUp
  url: https://nixtla.io/free-trial
- group: operate
  title: ''
  type: Support
  url: https://www.nixtla.io/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nixtla.io/docs/about/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nixtla.io/docs/about/privacy-notice
- group: company
  title: ''
  type: Website
  url: https://nixtla.io/
- group: commercial
  href: https://artifacts.apis.io/nixtla/terms/nixtla-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nixtla-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nixtla/privacy/nixtla-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nixtla-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nixtla/compliance/nixtla-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nixtla-compliance.yml
- group: other
  href: https://artifacts.apis.io/nixtla/eligibility/nixtla-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nixtla-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nixtla/ai-preferences/nixtla-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nixtla-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nixtla/data-license/nixtla-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nixtla-data-license.yml
created: '2026-07-17'
description: Nixtla is an enterprise time-series intelligence platform built around TimeGPT, the first foundation model for time series. Through a simple REST API and Python/R SDKs it delivers zero-shot forecasting (no training data required), batch and real-time anomaly detection, cross-validation, and fine-tuning of the foundation model on customer data. The Nixtla Forecast API (OpenAPI 3.1) exposes /v2 endpoints for forecasting, anomaly detection, online anomaly detection, cross-validation, fine-tuning, and fine-tuned-model management, authenticated with a bearer API key. Nixtla also maintains a widely used open-source forecasting ecosystem (StatsForecast, NeuralForecast, MLForecast, HierarchicalForecast, CoreForecast) with tens of millions of downloads, offers cloud, self-hosted, and air-gapped deployments, ships MCP tools for agentic time-series workflows, and is SOC 2 Type II compliant. Nixtla is backed by Techstars and True Ventures.
finops:
- has_sources: true
  method: derived
  name: Nixtla Finops
  primary_unit: ''
  service_category: ''
  slug: nixtla-finops
  template: true
image: https://www.nixtla.io/logo.png
layout: provider
mcp_servers:
- description: Nixtla ships MCP tools that expose TimeGPT time-series forecasting and anomaly detection to AI agents. Announced 2025-12-18 as part of Nixtla Enterprise's foundation-models + MCP + agentic release. Di
  name: Nixtla MCP Server
  slug: nixtla
modified: '2026-07-20'
name: Nixtla
nav: Providers
network: true
overview: 'Nixtla publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Anomaly Detection API, Cross Validation API, Excluded API, and 5 more. Tagged areas include Company, Time Series, Forecasting, Anomaly Detection, and Machine Learning.


  The Nixtla catalog on APIs.io includes 1 Spectral governance ruleset.


  Nixtla''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, engineering blog, pricing, and 31 more developer resources.'
plans:
- name: Nixtla Plans Pricing
  plan_count: 0
  slug: nixtla-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Nixtla API Rules
  rule_count: 56
  severity_counts:
    error: 49
    hint: 0
    info: 5
    warn: 2
  slug: nixtla-rules
score:
  band: developing
  composite: 52.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 17.9
      score: 20.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.4
  coverage:
    artifact_dirs: 38
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 55.3
    developer_ergonomics: 64.5
    discoverability: 71.7
    operational_transparency: 33.3
  previous_composite: 52.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nixtla/nixtla-2026-08-07T185350.png
security:
- kind: authentication
  name: Nixtla Authentication
  slug: nixtla-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Nixtla Domain Security
  slug: nixtla-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Nixtla Trust Center
  slug: nixtla-trust-center
  summary_line: SOC 2 Type II
skill_count: 3
skills:
- name: Detect anomalies in time series with TimeGPT
  slug: nixtla-anomaly-detection
  url: https://artifacts.apis.io/nixtla/skills/nixtla-anomaly-detection.md
- name: Fine-tune and reuse a TimeGPT model
  slug: nixtla-finetune
  url: https://artifacts.apis.io/nixtla/skills/nixtla-finetune.md
- name: Forecast a time series with TimeGPT
  slug: nixtla-forecast
  url: https://artifacts.apis.io/nixtla/skills/nixtla-forecast.md
slug: nixtla
tags:
- Company
- Time Series
- Forecasting
- Anomaly Detection
- Machine Learning
- Artificial Intelligence
- Foundation Models
- Predictive Analytics
- Data Science
website: https://nixtla.io/
---
