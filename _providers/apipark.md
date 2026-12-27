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
    error_semantics: false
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
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: APIPark Agentic Access
  operation_count: 5
  slug: apipark-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.apipark.com/v1
  baseurl_source: declared
  description: The AI Models API from APIPark — 1 operation(s) for ai models.
  name: APIPark AI Models API
  slug: apipark-ai-models-api
- baseURL: https://api.apipark.com/v1
  baseurl_source: declared
  description: The Services API from APIPark — 1 operation(s) for services.
  name: APIPark Services API
  slug: apipark-services-api
- baseURL: https://api.apipark.com/v1
  baseurl_source: declared
  description: The Subscriptions API from APIPark — 1 operation(s) for subscriptions.
  name: APIPark Subscriptions API
  slug: apipark-subscriptions-api
- baseURL: https://api.apipark.com/v1
  baseurl_source: declared
  description: The Teams API from APIPark — 1 operation(s) for teams.
  name: APIPark Teams API
  slug: apipark-teams-api
artifact_total: 37
collections:
- collection_type: open
  name: APIPark AI Models API
  slug: open-apipark-ai-models-api
- collection_type: open
  name: APIPark AI Models Services API
  slug: open-apipark-services-api
- collection_type: open
  name: APIPark AI Models Subscriptions API
  slug: open-apipark-subscriptions-api
- collection_type: open
  name: APIPark AI Models Teams API
  slug: open-apipark-teams-api
common:
- group: design
  href: https://artifacts.apis.io/apipark/conventions/apipark-conventions.yml
  title: ''
  type: Conventions
  url: conventions/apipark-conventions.yml
- group: design
  href: https://artifacts.apis.io/apipark/rules/apipark-rules.yml
  title: ''
  type: Spectral
  url: rules/apipark-rules.yml
- group: design
  href: https://artifacts.apis.io/apipark/rules/apipark-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/apipark-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/apipark/vocabulary/apipark-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apipark-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/apipark/data-model/apipark-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apipark-data-model.yml
- group: design
  href: https://artifacts.apis.io/apipark/conformance/apipark-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apipark-conformance.yml
- group: other
  href: https://artifacts.apis.io/apipark/hosts/apipark-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apipark-hosts.yml
- group: other
  href: https://artifacts.apis.io/apipark/vendors/apipark-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apipark-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.apipark.com/docs/1.1-beta/quick
- group: commercial
  href: https://artifacts.apis.io/apipark/plans/apipark-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apipark-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apipark/rate-limits/apipark-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apipark-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apipark/finops/apipark-finops.yml
  title: ''
  type: FinOps
  url: finops/apipark-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/APIParkLab/APIPark/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/APIParkLab/APIPark/releases
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/APIParkLab/APIPark/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/apipark/agentic-access/apipark-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apipark-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apipark/security/apipark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apipark-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/apipark/authentication/apipark-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apipark-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://apipark.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.apipark.com/docs/overview
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/APIParkLab
- group: company
  title: ''
  type: Blog
  url: https://apipark.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.apipark.com/docs/release
created: '2025-03-01'
description: APIPark is an open-source, cloud-native AI gateway and API developer portal that helps developers and enterprises manage, integrate, and deploy AI and API services. It supports 100+ AI models from all major AI providers, provides API lifecycle management, authentication, rate limiting, and cluster deployment for large-scale traffic. Teams can combine AI models with custom prompts to create new AI-powered services such as sentiment analysis, translation, or data analysis.
examples:
- key_count: 5
  name: APIPark Ai Model Example
  slug: apipark-ai-model-example
- key_count: 7
  name: APIPark Service Example
  slug: apipark-service-example
features:
- description: Unified AI gateway supporting 100+ AI models from OpenAI, Anthropic, Google, Meta, Mistral, and other major providers.
  name: AI Gateway
- description: Combine AI models with custom system prompts to create new API services for specific use cases.
  name: Prompt Engineering
- description: Full-featured developer portal for publishing, discovering, and subscribing to API services.
  name: API Developer Portal
- description: Team-based multi-tenancy for separating API services and subscriptions across organizational units.
  name: Multi-Tenant Teams
- description: Complete API lifecycle from service creation through publication, subscription, and deprecation.
  name: API Lifecycle Management
- description: Built-in API key authentication, rate limiting, and traffic management for all published services.
  name: Rate Limiting and Authentication
- description: Cloud-native cluster deployment supporting large-scale production traffic with high availability.
  name: Cluster Deployment
finops:
- has_sources: false
  method: generated
  name: APIPark Finops
  primary_unit: request
  service_category: API
  slug: apipark-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apipark.png
json_schemas:
- name: APIPark AI Model
  property_count: 5
  slug: apipark-ai-model
- name: APIPark Service
  property_count: 7
  slug: apipark-service
json_structures:
- name: APIPark Ai Model Structure
  property_count: 5
  slug: apipark-ai-model-structure
- name: APIPark Service Structure
  property_count: 7
  slug: apipark-service-structure
jsonld:
- class_count: 13
  name: Apipark Context
  property_count: 1
  slug: apipark-context
layout: provider
modified: '2026-05-19'
name: APIPark
nav: Providers
network: true
overview: 'APIPark publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including AI Models API, Services API, Subscriptions API, and 1 more. Tagged areas include AI Gateway, API Gateway, API Management, Developer Portal, and LLM.


  The APIPark catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  APIPark''s developer surface includes getting-started guide, authentication, documentation, engineering blog, changelog, and 18 more developer resources.'
plans:
- name: APIPark Plans Pricing
  plan_count: 3
  slug: apipark-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 5
  name: APIPark Rate Limits
  slug: apipark-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: APIPark — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apipark-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: APIPark API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: apipark-rules
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: base
      contribution: -1.39
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.29
  coverage:
    artifact_dirs: 31
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 31.8
    contract_quality: 67.3
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 25.0
  previous_composite: 36.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apipark/apipark-2026-06-20T172255.png
security:
- kind: authentication
  name: APIPark Authentication
  slug: apipark-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: APIPark Domain Security
  slug: apipark-domain-security
  summary_line: TLSv1.3 · HSTS
slug: apipark
solutions:
- description: Free, Apache 2.0 licensed self-hosted deployment for organizations with full control over infrastructure.
  name: Open Source
- description: Managed cloud deployment for teams who prefer not to manage infrastructure.
  name: Cloud
- description: Enterprise support, SLA guarantees, and professional services for large-scale deployments.
  name: Enterprise
tags:
- AI Gateway
- API Gateway
- API Management
- Developer Portal
- LLM
- Open Source
use_cases:
- description: Standardize access to 100+ AI models through a unified API interface, enabling model switching without code changes.
  name: AI API Standardization
- description: Combine AI models with custom prompts to create specialized AI-powered APIs for specific domains.
  name: AI Service Creation
- description: Govern AI model access, usage costs, and rate limits across multiple teams from a centralized portal.
  name: Enterprise AI Governance
- description: Build an internal API marketplace for teams to discover and subscribe to AI and traditional API services.
  name: Internal API Marketplace
website: https://apipark.com/
---
