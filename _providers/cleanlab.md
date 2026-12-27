---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: na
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
  score: 21.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Cleanlab Agentic Access
  operation_count: 3
  slug: cleanlab-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- description: The original open-source cleanlab Python library for data-centric AI - finds and fixes label errors, outliers, and other data issues using confident learning. Runs locally (pip install cleanlab); free
  name: Open-Source Library
  slug: open-source-library
- baseURL: https://api.cleanlab.ai/api/v1/openai_trustworthy_llm
  baseurl_source: declared
  description: The Codex API from Cleanlab — 1 operation(s) for codex.
  name: Cleanlab Codex API
  slug: cleanlab-codex-api
- baseURL: https://api.cleanlab.ai/api/v1/openai_trustworthy_llm
  baseurl_source: declared
  description: The Studio API from Cleanlab — 1 operation(s) for studio.
  name: Cleanlab Studio API
  slug: cleanlab-studio-api
- baseURL: https://api.cleanlab.ai/api/v1/openai_trustworthy_llm
  baseurl_source: declared
  description: The TLM API from Cleanlab — 1 operation(s) for tlm.
  name: Cleanlab TLM API
  slug: cleanlab-tlm-api
artifact_total: 18
asyncapis:
- description: AsyncAPI 2.6 description of the Trustworthy Language Model (TLM) **chat completion streaming** surface. Cleanlab does not publish a WebSocket API. The TLM is exposed via an OpenAI-compatible Chat Comp
  name: Cleanlab TLM Chat Completions Streaming (HTTP + SSE)
  slug: cleanlab-asyncapi
collections:
- collection_type: open
  name: Cleanlab Codex API
  slug: open-cleanlab-codex-api
- collection_type: open
  name: Cleanlab Codex Studio API
  slug: open-cleanlab-studio-api
- collection_type: open
  name: Cleanlab Codex TLM API
  slug: open-cleanlab-tlm-api
- collection_type: open
  name: Cleanlab API
  slug: open-cleanlab
common:
- group: other
  href: https://artifacts.apis.io/cleanlab/capabilities/cleanlab-capability-edges.yml
  title: Cleanlab Business Capability Map
  type: CapabilityMap
  url: capabilities/cleanlab-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cleanlab/agentic-access/cleanlab-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cleanlab-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cleanlab/security/cleanlab-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cleanlab-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cleanlab/security/cleanlab-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cleanlab-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cleanlab/security/cleanlab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cleanlab-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cleanlab/authentication/cleanlab-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cleanlab-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cleanlab
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cleanlab
- group: company
  title: ''
  type: Website
  url: https://cleanlab.ai
- group: docs
  title: ''
  type: Documentation
  url: https://help.cleanlab.ai
- group: commercial
  href: https://artifacts.apis.io/cleanlab/plans/cleanlab-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cleanlab-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cleanlab/rate-limits/cleanlab-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cleanlab-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cleanlab/finops/cleanlab-finops.yml
  title: ''
  type: FinOps
  url: finops/cleanlab-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://cleanlab.ai/blog/
- group: other
  href: https://artifacts.apis.io/cleanlab/compliance/cleanlab-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cleanlab-compliance.yml
created: '2026-06-21'
description: Cleanlab is a data-and-AI trust platform. Its Trustworthy Language Model (TLM) wraps any LLM with a real-time trustworthiness score to catch hallucinations, Cleanlab Studio curates and labels training data and deploys reliable ML models, and Codex adds a safety, guardrail, and remediation layer for AI assistants and RAG. The open-source cleanlab library underpins it all with data-centric AI.
finops:
- has_sources: true
  method: generated
  name: Cleanlab Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: cleanlab-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cleanlab.png
layout: provider
modified: '2026-06-21'
name: Cleanlab
nav: Providers
network: true
overview: 'Cleanlab publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Codex API, Studio API, TLM API, and 1 more. Tagged areas include Artificial Intelligence, LLM, Trustworthiness, Data Quality, and Guardrails.


  The Cleanlab catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Cleanlab''s developer surface includes authentication, documentation, engineering blog, and 12 more developer resources.'
plans:
- name: Cleanlab Plans Pricing
  plan_count: 5
  slug: cleanlab-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 4
  name: Cleanlab Rate Limits
  slug: cleanlab-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: Cleanlab — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: cleanlab-asyncapi-spectral-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.46
  coverage:
    artifact_dirs: 18
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 11.4
    contract_quality: 56.0
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 35.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cleanlab/cleanlab-2026-07-25T205631.png
security:
- kind: authentication
  name: Cleanlab Authentication
  slug: cleanlab-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Cleanlab Domain Security
  slug: cleanlab-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cleanlab Vulnerability Disclosure
  slug: cleanlab-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Cleanlab Trust Center
  slug: cleanlab-trust-center
  summary_line: SOC 2
slug: cleanlab
tags:
- Artificial Intelligence
- LLM
- Trustworthiness
- Data Quality
- Guardrails
- Real-Time
website: https://cleanlab.ai
---
