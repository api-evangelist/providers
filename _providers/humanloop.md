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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Humanloop Agentic Access
  operation_count: 20
  slug: humanloop-agentic-access
  summary_line: 20 operations · 8 acting
api_count: 1
apis:
- description: The Humanloop REST API and SDKs covered prompts, tools, datasets, evaluations, evaluators, and logs for LLM applications. Developers called prompt endpoints from production to capture logs, ran evalua
  name: Humanloop LLM Platform API
  slug: llm-platform
- baseURL: https://api.humanloop.com/v5
  baseurl_source: declared
  description: The Datasets API from Humanloop — 2 operation(s) for datasets.
  name: Humanloop Datasets API
  slug: humanloop-datasets-api
- baseURL: https://api.humanloop.com/v5
  baseurl_source: declared
  description: The Evaluators API from Humanloop — 2 operation(s) for evaluators.
  name: Humanloop Evaluators API
  slug: humanloop-evaluators-api
- baseURL: https://api.humanloop.com/v5
  baseurl_source: declared
  description: The Logs API from Humanloop — 2 operation(s) for logs.
  name: Humanloop Logs API
  slug: humanloop-logs-api
- baseURL: https://api.humanloop.com/v5
  baseurl_source: declared
  description: The Prompts API from Humanloop — 4 operation(s) for prompts.
  name: Humanloop Prompts API
  slug: humanloop-prompts-api
- baseURL: https://api.humanloop.com/v5
  baseurl_source: declared
  description: The Sessions API from Humanloop — 2 operation(s) for sessions.
  name: Humanloop Sessions API
  slug: humanloop-sessions-api
- baseURL: https://api.humanloop.com/v5
  baseurl_source: declared
  description: The Tools API from Humanloop — 2 operation(s) for tools.
  name: Humanloop Tools API
  slug: humanloop-tools-api
artifact_total: 21
collections:
- collection_type: open
  name: Humanloop Datasets API
  slug: open-humanloop-datasets-api
- collection_type: open
  name: Humanloop Datasets Evaluators API
  slug: open-humanloop-evaluators-api
- collection_type: open
  name: Humanloop Datasets Logs API
  slug: open-humanloop-logs-api
- collection_type: open
  name: Humanloop Datasets Prompts API
  slug: open-humanloop-prompts-api
- collection_type: open
  name: Humanloop Datasets Sessions API
  slug: open-humanloop-sessions-api
- collection_type: open
  name: Humanloop Datasets Tools API
  slug: open-humanloop-tools-api
- collection_type: open
  name: Humanloop API
  slug: open-humanloop
common:
- group: commercial
  href: https://artifacts.apis.io/humanloop/plans/humanloop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/humanloop-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/humanloop/rate-limits/humanloop-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/humanloop-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/humanloop/finops/humanloop-finops.yml
  title: ''
  type: FinOps
  url: finops/humanloop-finops.yml
- group: other
  href: https://artifacts.apis.io/humanloop/capabilities/humanloop-capability-edges.yml
  title: Humanloop Business Capability Map
  type: CapabilityMap
  url: capabilities/humanloop-capability-edges.yml
- group: other
  title: Anthropic
  type: ParentCompany
  url: https://apis.io/providers/anthropic/
- group: agent
  href: https://artifacts.apis.io/humanloop/agentic-access/humanloop-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/humanloop-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/humanloop/security/humanloop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/humanloop-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/humanloop/authentication/humanloop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/humanloop-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://humanloop.com
- group: docs
  title: ''
  type: Documentation
  url: https://humanloop.com/docs
- group: company
  title: ''
  type: Blog
  url: https://humanloop.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/humanloop
- group: docs
  title: ''
  type: MigrationGuide
  url: https://humanloop.com/docs/guides/migrating-from-humanloop
- group: other
  title: ''
  type: MediaKit
  url: https://humanloop.com/media-kit
- group: commercial
  title: ''
  type: TermsOfService
  url: https://humanloop.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://humanloop.com/privacy
- group: company
  title: ''
  type: Twitter
  url: https://x.com/humanloop
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/humanloop
- group: agent
  title: ''
  type: LlmsText
  url: https://humanloop.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/humanloop/terms/humanloop-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/humanloop-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/humanloop/privacy/humanloop-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/humanloop-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/humanloop/eligibility/humanloop-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/humanloop-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/humanloop/ai-preferences/humanloop-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/humanloop-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/humanloop/data-license/humanloop-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/humanloop-data-license.yml
created: '2026-05-23'
description: Humanloop was an LLM development platform for managing prompts, datasets, evaluations, and production observability of LLM applications, used by AI product teams at companies like Duolingo and Gusto. The platform offered a collaborative prompt editor, versioned prompts and tools, evaluation runs (LLM-as-judge and code-based), dataset management, online evaluators, and full request logging across OpenAI, Anthropic, Google, and other providers, with Python and TypeScript SDKs and a REST API. In 2025 the Humanloop team was acquired by Anthropic and the company has announced it is sunsetting the standalone platform; an official migration guide is published for existing customers. This record captures the historical API surface for archival and discovery purposes.
finops:
- has_sources: false
  method: generated
  name: Humanloop Finops
  primary_unit: ''
  service_category: API
  slug: humanloop-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/humanloop.png
layout: provider
modified: '2026-05-23'
name: Humanloop
nav: Providers
network: true
overview: 'Humanloop publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Datasets API, Evaluators API, Logs API, and 4 more. Tagged areas include LLM Platform, Prompt Management, Evaluation, LLMOps, and Observability.


  The Humanloop catalog on APIs.io includes 1 Spectral governance ruleset.


  Humanloop''s developer surface includes authentication, documentation, engineering blog, and 21 more developer resources.'
plans:
- name: Humanloop Plans Pricing
  plan_count: 1
  slug: humanloop-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 2
  name: Humanloop Rate Limits
  slug: humanloop-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Humanloop API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: humanloop-rules
score:
  band: thin
  composite: 37.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 35.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.16
  coverage:
    artifact_dirs: 23
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 13.6
    contract_quality: 48.0
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 37.2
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
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/humanloop/humanloop-2026-06-20T182933.png
security:
- kind: authentication
  name: Humanloop Authentication
  slug: humanloop-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Humanloop Domain Security
  slug: humanloop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: humanloop
tags:
- LLM Platform
- Prompt Management
- Evaluation
- LLMOps
- Observability
- Datasets
- Prompts
- Tools
- Logs
- Multi-Provider
- Sunsetting
- Acquired
website: https://humanloop.com
---
