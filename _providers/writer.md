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
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: paginated
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.0
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Writer Agentic Access
  operation_count: 30
  slug: writer-agentic-access
  summary_line: 30 operations · 19 acting
api_count: 1
apis:
- baseURL: https://api.writer.com/v1
  baseurl_source: declared
  description: The File API API from Writer — 4 operation(s) for file api.
  name: Writer File API
  slug: writer-file-api-api
- baseURL: https://api.writer.com/v1
  baseurl_source: declared
  description: The Generation API API from Writer — 5 operation(s) for generation api.
  name: Writer Generation API
  slug: writer-generation-api-api
- baseURL: https://api.writer.com/v1
  baseurl_source: declared
  description: The KG API API from Writer — 5 operation(s) for kg api.
  name: Writer KG API
  slug: writer-kg-api-api
- baseURL: https://api.writer.com/v1
  baseurl_source: declared
  description: The template API from Writer — 4 operation(s) for template.
  name: Writer Template API
  slug: writer-template-api
- baseURL: https://api.writer.com/v1
  baseurl_source: declared
  description: The Tools API API from Writer — 2 operation(s) for tools api.
  name: Writer Tools API
  slug: writer-tools-api-api
- baseURL: https://api.writer.com/v1
  baseurl_source: declared
  description: The Translation API from Writer — 1 operation(s) for translation.
  name: Writer Translation API
  slug: writer-translation-api
- baseURL: https://api.writer.com/v1
  baseurl_source: declared
  description: The Vision API from Writer — 1 operation(s) for vision.
  name: Writer Vision API
  slug: writer-vision-api
artifact_total: 22
collections:
- collection_type: open
  name: File API API
  slug: open-writer-file-api-api
- collection_type: open
  name: File API Generation API API
  slug: open-writer-generation-api-api
- collection_type: open
  name: File API KG API API
  slug: open-writer-kg-api-api
- collection_type: open
  name: File API template API
  slug: open-writer-template-api
- collection_type: open
  name: File API Tools API API
  slug: open-writer-tools-api-api
- collection_type: open
  name: File API Translation API
  slug: open-writer-translation-api
- collection_type: open
  name: File API Vision API
  slug: open-writer-vision-api
- collection_type: open
  name: API
  slug: open-writer
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://writer.com/plans/
- group: agent
  href: https://artifacts.apis.io/writer/agentic-access/writer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/writer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/writer/security/writer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/writer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/writer/authentication/writer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/writer-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/writer
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getwriter
- group: company
  title: ''
  type: Website
  url: https://writer.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.writer.com/
- group: commercial
  href: https://artifacts.apis.io/writer/plans/writer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/writer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/writer/rate-limits/writer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/writer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/writer/finops/writer-finops.yml
  title: ''
  type: FinOps
  url: finops/writer-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://api.writer.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://writer.com/blog/feed/
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/writer/cerebro/blob/9dd6c92664bc6d15430a821b97995b4a53294a6d/.spectral.yaml
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/writer/skills
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/writer/aperio
created: '2026-05-08'
description: Writer is a generative AI platform purpose-built for the enterprise. The Writer AI Studio Platform API exposes the proprietary Palmyra family of LLMs, knowledge-graph retrieval, no-code Application invocation, tool calling, vision, translation, and content guardrails for enterprise content, summarization, and process-automation workflows.
finops:
- has_sources: true
  method: generated
  name: Writer Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: writer-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/writer.png
layout: provider
modified: '2026-09-16'
name: Writer
nav: Providers
network: true
overview: 'Writer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including File API, Generation API, KG API, and 4 more. Tagged areas include Artificial Intelligence, LLM, Enterprise, Content Generation, and Palmyra.


  The Writer catalog on APIs.io includes 1 Spectral governance ruleset.


  Writer''s developer surface includes pricing, authentication, documentation, engineering blog, and 12 more developer resources.'
plans:
- name: Writer Plans Pricing
  plan_count: 2
  slug: writer-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 3
  name: Writer Rate Limits
  slug: writer-rate-limits
rules:
- authorship: provider
  effective_rule_count: 43
  extends:
  - spectral:oas
  name: Writer — cerebro rules
  rule_count: 2
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 0
  slug: writer-cerebro-spectral-rules
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 17.9
      score: 5.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.66
  coverage:
    artifact_dirs: 16
    catalog_earned: 63.0
    catalog_earned_first_party: 23.0
    catalog_gap: 52.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.1
  facets:
    access_clarity: 25.5
    contract_governance: 45.5
    contract_quality: 54.0
    developer_ergonomics: 36.5
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 36.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 5.5
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/writer/writer-2026-06-20T201632.png
security:
- kind: authentication
  name: Writer Authentication
  slug: writer-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Writer Domain Security
  slug: writer-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: writer
tags:
- Artificial Intelligence
- LLM
- Enterprise
- Content Generation
- Palmyra
- Agents
- Foundation Models
website: https://writer.com/
---
