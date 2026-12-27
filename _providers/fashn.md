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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: FASHN AI Agentic Access
  operation_count: 2
  slug: fashn-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 2
apis:
- baseURL: https://api.fashn.ai
  baseurl_source: declared
  description: Your organization's account
  name: FASHN AI Account API
  slug: fashn-account-api
- baseURL: https://api.fashn.ai
  baseurl_source: declared
  description: The FASHN Agent, which plans and runs the steps for a request in plain language
  name: FASHN AI Agent API
  slug: fashn-agent-api
- baseURL: https://api.fashn.ai
  baseurl_source: declared
  description: AI prediction operations
  name: FASHN AI Predictions API
  slug: fashn-predictions-api
artifact_total: 20
collections:
- collection_type: open
  name: FASHN AI Predictions API
  slug: open-fashn-predictions-api
- collection_type: open
  name: FASHN AI API
  slug: open-fashn
common:
- group: design
  href: https://artifacts.apis.io/fashn/rules/fashn-rules.yml
  title: ''
  type: Spectral
  url: rules/fashn-rules.yml
- group: design
  href: https://artifacts.apis.io/fashn/json-ld/fashn-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fashn-context.jsonld
- group: design
  href: https://artifacts.apis.io/fashn/vocabulary/fashn-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fashn-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fashn/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fashn/data-model/fashn-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fashn-data-model.yml
- group: design
  href: https://artifacts.apis.io/fashn/errors/fashn-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fashn-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fashn/conformance/fashn-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fashn-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fashn/llms/fashn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fashn-llms.txt
- group: agent
  href: https://artifacts.apis.io/fashn/well-known/fashn-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fashn-well-known.yml
- group: other
  href: https://artifacts.apis.io/fashn/hosts/fashn-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fashn-hosts.yml
- group: build
  href: https://artifacts.apis.io/fashn/integrations/fashn-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fashn-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fashn/vendors/fashn-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fashn-vendors.yml
- group: build
  href: https://artifacts.apis.io/fashn/packages/fashn-packages.yml
  title: ''
  type: SDKs
  url: packages/fashn-packages.yml
- group: build
  href: https://artifacts.apis.io/fashn/packages/fashn-packages.yml
  title: ''
  type: Packages
  url: packages/fashn-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fashn.ai/legal/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.fashn.ai/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fashn.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fashn.ai/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://fashn.ai/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://fashn.ai/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.fashn.ai/api-reference/reframe
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fashn.ai/getting-started/api-setup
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
description: FASHN AI is an AI-first company specializing in human‑centric generative image models tailored for fashion applications. Their public API provides an asynchronous prediction workflow against a catalog of models, including Try‑On Max, Product to Model, Face to Model, Model Create, Model Swap, Edit, Reframe, Image to Video, and Background Remove. The platform enables developers and brands to integrate realistic virtual try‑on experiences, automate product visualizations, and accelerate creative workflows across e‑commerce, marketing, and design pipelines.
finops:
- has_sources: false
  method: generated
  name: FASHN AI Finops
  primary_unit: request
  service_category: API
  slug: fashn-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fashn.png
json_schemas:
- name: AgentImagesRequest
  property_count: 5
  slug: fashn-agent-images-request
- name: AgentRun
  property_count: 5
  slug: fashn-agent-run
- name: AgentVideosRequest
  property_count: 6
  slug: fashn-agent-videos-request
- name: CreditsResponse
  property_count: 1
  slug: fashn-credits-response
- name: FaceToModelRequest
  property_count: 2
  slug: fashn-face-to-model-request
- name: StatusResponse
  property_count: 4
  slug: fashn-status-response
jsonld:
- class_count: 33
  name: Fashn Context
  property_count: 43
  slug: fashn-context
layout: provider
modified: '2026-05-19'
name: FASHN AI
nav: Providers
network: true
overview: 'FASHN AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Account API, Agent API, and Predictions API. Tagged areas include Artificial Intelligence, Clothing, Fashion, Virtual Try-On, and Generative AI.


  The FASHN AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FASHN AI''s developer surface includes support, pricing, changelog, API reference, getting-started guide, authentication, documentation, and 31 more developer resources.'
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
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: FASHN AI API Rules
  rule_count: 64
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 4
  slug: fashn-rules
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 17.9
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.86
  coverage:
    artifact_dirs: 30
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 16.2
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 79.1
    developer_ergonomics: 55.2
    discoverability: 83.9
    operational_transparency: 40.5
  previous_composite: 36.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 33.3
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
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
skill_count: 1
skills:
- name: fashn-create-image-run
  slug: fashn-create-image-run
  url: https://artifacts.apis.io/fashn/skills/fashn-create-image-run.md
slug: fashn
tags:
- Artificial Intelligence
- Clothing
- Fashion
- Virtual Try-On
- Generative AI
website: https://fashn.ai/
---
