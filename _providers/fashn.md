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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.2
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: FASHN AI Agentic Access
  operation_count: 2
  slug: fashn-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.fashn.ai/v1
  baseurl_source: declared
  description: The Predictions API from FASHN AI — 2 operation(s) for predictions.
  name: FASHN AI Predictions API
  slug: fashn-predictions-api
artifact_total: 10
collections:
- collection_type: open
  name: FASHN AI Predictions API
  slug: open-fashn-predictions-api
- collection_type: open
  name: FASHN AI API
  slug: open-fashn
common:
- group: commercial
  href: https://artifacts.apis.io/fashn/plans/fashn-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fashn-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fashn/rate-limits/fashn-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fashn-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fashn/finops/fashn-finops.yml
  title: ''
  type: FinOps
  url: finops/fashn-finops.yml
- group: agent
  href: https://artifacts.apis.io/fashn/agentic-access/fashn-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fashn-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fashn/security/fashn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fashn-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fashn/authentication/fashn-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fashn-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fashn-AI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fashn
- group: company
  title: ''
  type: Website
  url: https://fashn.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://fashn.ai/products/api
- group: docs
  title: ''
  type: API Documentation
  url: https://docs.fashn.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.fashn.ai/api
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.fashn.ai/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://fashn.ai/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fashn-ai/fashn-skill
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://fashn.ai/.well-known/agent-skills/index.json
created: '2025-03-01'
description: FASHN AI is an AI-first company specializing in human-centric generative image models tailored for fashion applications. The public API offers an asynchronous prediction workflow against a catalog of models including Try-On Max, Product to Model, Face to Model, Model Create, Model Swap, Edit, Reframe, Image to Video, and Background Remove.
finops:
- has_sources: false
  method: generated
  name: FASHN AI Finops
  primary_unit: request
  service_category: API
  slug: fashn-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fashn.png
layout: provider
modified: '2026-05-19'
name: FASHN AI
nav: Providers
network: true
overview: 'FASHN AI publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Predictions API. Tagged areas include Artificial Intelligence, Clothing, Fashion, and Virtual Try-On.


  The FASHN AI catalog on APIs.io includes 1 Spectral governance ruleset.


  FASHN AI''s developer surface includes authentication, documentation, engineering blog, and 13 more developer resources.'
plans:
- name: FASHN AI Plans Pricing
  plan_count: 3
  slug: fashn-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 5
  name: FASHN AI Rate Limits
  slug: fashn-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: FASHN AI API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: fashn-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.7
  coverage:
    artifact_dirs: 17
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 69.6
    developer_ergonomics: 36.5
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 33.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.2
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fashn/fashn-2026-06-20T181047.png
security:
- kind: authentication
  name: FASHN AI Authentication
  slug: fashn-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: FASHN AI Domain Security
  slug: fashn-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: fashn
tags:
- Artificial Intelligence
- Clothing
- Fashion
- Virtual Try-On
website: https://fashn.ai/
---
