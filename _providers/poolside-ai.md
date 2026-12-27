---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
- acting_count: 2
  human_in_the_loop: 0
  name: Poolside Agentic Access
  operation_count: 3
  slug: poolside-ai-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- description: Poolside's own admin API (/poolside/v1) for automating user and team administration on a deployment - create/get/update/delete users, and add, remove, or replace team membership - as an alternative or
  name: Poolside Identity Management API
  slug: poolside-identity-management-api
- description: SCIM 2.0 provisioning endpoint (/scim) for connecting an external identity provider (Okta, Entra ID, etc.) to automatically provision and deprovision Poolside users on a deployment.
  name: Poolside SCIM API
  slug: poolside-scim-api
- baseURL: https://<api-domain>/openai/v1
  baseurl_source: declared
  description: The chat API from Poolside — 2 operation(s) for chat.
  name: Poolside Chat API
  slug: poolside-ai-chat-api
- baseURL: https://<api-domain>/openai/v1
  baseurl_source: declared
  description: The models API from Poolside — 1 operation(s) for models.
  name: Poolside Models API
  slug: poolside-ai-models-api
artifact_total: 15
collections:
- collection_type: open
  name: OpenAI Compatible chat API
  slug: open-poolside-ai-chat-api
- collection_type: open
  name: OpenAI Compatible chat models API
  slug: open-poolside-ai-models-api
common:
- group: auth
  href: https://artifacts.apis.io/poolside-ai/security/poolside-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/poolside-ai-domain-security.yml
- group: other
  href: https://artifacts.apis.io/poolside-ai/capabilities/poolside-ai-capability-edges.yml
  title: Poolside Business Capability Map
  type: CapabilityMap
  url: capabilities/poolside-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/poolside-ai/agentic-access/poolside-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/poolside-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/poolside-ai/security/poolside-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/poolside-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/poolside-ai/security/poolside-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/poolside-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/poolside-ai/authentication/poolside-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/poolside-ai-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/poolsideai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/poolsideai
- group: company
  title: ''
  type: Website
  url: https://poolside.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.poolside.ai/
- group: commercial
  href: https://artifacts.apis.io/poolside-ai/plans/poolside-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/poolside-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/poolside-ai/rate-limits/poolside-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/poolside-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/poolside-ai/finops/poolside-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/poolside-ai-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://poolside.ai/blog
created: '2026-07-02'
description: Poolside is an AI foundation model lab (founded 2023 by former GitHub CTO Jason Warner and Eiso Kant) building open-weight foundation models - the Laguna family - purpose-built for agentic software engineering. Poolside does not run a shared public SaaS API the way OpenAI or Groq do. Instead it publishes a full, public API reference (docs.poolside.ai) for an OpenAI-compatible inference API plus an admin/identity API, but the API itself only comes alive once a customer has a provisioned Poolside deployment - into their own AWS/Azure/Google Cloud VPC, on customer-owned NVIDIA GPU clusters via Helm, or fully air-gapped on-prem. There is no public signup page, free tier, or published pricing; access is arranged directly with Poolside's sales team. Separately, Poolside's smaller open-weight model, Laguna XS 2.1, can be called by anyone through third-party inference hosts such as OpenRouter, which is the closest thing to a public, self-serve way to hit a Poolside model over HTTP.
finops:
- has_sources: true
  method: generated
  name: Poolside Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: poolside-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/poolside-ai.png
layout: provider
modified: '2026-07-02'
name: Poolside
nav: Providers
network: true
overview: 'Poolside publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Chat API, Models API, and 2 more. Tagged areas include Artificial Intelligence, LLM, Foundation Models, Agentic Coding, and Software Engineering.


  The Poolside catalog on APIs.io includes 1 Spectral governance ruleset.


  Poolside''s developer surface includes authentication, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Poolside Plans Pricing
  plan_count: 3
  slug: poolside-ai-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 3
  name: Poolside Rate Limits
  slug: poolside-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Poolside API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: poolside-ai-rules
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.92
      facet: regulatory
      mean: 17.9
      score: 24.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.88
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 53.7
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 31.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/poolside-ai/poolside-ai-2026-10-11T112908.png
security:
- kind: authentication
  name: Poolside Authentication
  slug: poolside-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Poolside Domain Security
  slug: poolside-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Poolside Vulnerability Disclosure
  slug: poolside-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Poolside Trust Center
  slug: poolside-ai-trust-center
  summary_line: SOC 2, ISO 27001
slug: poolside-ai
tags:
- Artificial Intelligence
- LLM
- Foundation Models
- Agentic Coding
- Software Engineering
- Enterprise
- On-Prem
- Open Weights
website: https://poolside.ai/
---
