---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Sciforium Agentic Access
  operation_count: 1
  slug: sciforium-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 3
apis:
- description: Public remote Model Context Protocol server, advertised in the docs host well-known MCP documents, that lets agents search and read the Sciforium documentation without authentication.
  name: Sciforium Docs MCP
  slug: sciforium-docs-mcp
- baseURL: https://api.sciforium.com
  baseurl_source: declared
  description: The Chat Completions API from Sciforium, for chat completions.
  name: Sciforium Chat Completions API
  slug: sciforium-chat-completions-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/sciforium/llms/sciforium-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sciforium-llms.txt
- group: agent
  href: https://artifacts.apis.io/sciforium/agentic-access/sciforium-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sciforium-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/sciforium/rate-limits/sciforium-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sciforium-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sciforium/plans/sciforium-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sciforium-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sciforium/rules/sciforium-rules.yml
  title: ''
  type: Spectral
  url: rules/sciforium-rules.yml
- group: design
  href: https://artifacts.apis.io/sciforium/json-ld/sciforium-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sciforium-context.jsonld
- group: design
  href: https://artifacts.apis.io/sciforium/vocabulary/sciforium-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sciforium-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sciforium/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sciforium/data-model/sciforium-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sciforium-data-model.yml
- group: design
  href: https://artifacts.apis.io/sciforium/conventions/sciforium-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sciforium-conventions.yml
- group: design
  href: https://artifacts.apis.io/sciforium/errors/sciforium-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sciforium-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sciforium/conformance/sciforium-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sciforium-conformance.yml
- group: other
  href: https://artifacts.apis.io/sciforium/a2a/sciforium-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sciforium-a2a.yml
- group: build
  href: https://artifacts.apis.io/sciforium/mcp/sciforium-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/sciforium-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sciforium/well-known/sciforium-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sciforium-well-known.yml
- group: other
  href: https://artifacts.apis.io/sciforium/hosts/sciforium-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sciforium-hosts.yml
- group: other
  href: https://artifacts.apis.io/sciforium/vendors/sciforium-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sciforium-vendors.yml
- group: build
  href: https://artifacts.apis.io/sciforium/packages/sciforium-packages.yml
  title: ''
  type: SDKs
  url: packages/sciforium-packages.yml
- group: build
  href: https://artifacts.apis.io/sciforium/packages/sciforium-packages.yml
  title: ''
  type: Packages
  url: packages/sciforium-packages.yml
- group: auth
  href: https://artifacts.apis.io/sciforium/authentication/sciforium-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sciforium-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sciforium/security/sciforium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sciforium-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sciforium.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sciforium.com
- group: docs
  title: ''
  type: APIReference
  url: https://console.sciforium.com/model-library
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sciforium.com/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.sciforium.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sciforium
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sciforium.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://console.sciforium.com/signup
- group: start
  title: ''
  type: Login
  url: https://console.sciforium.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sciforium.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sciforium.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://docs.sciforium.com/support-and-feedback
- group: start
  title: ''
  type: Portal
  url: https://console.sciforium.com/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.sciforium.ai/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.sciforium.ai/privacy-policy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.sciforium.ai/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://www.sciforium.ai/privacy-policy
created: '2026-12-23'
description: Sciforium is a serverless AI inference platform running open-source and frontier models (LLMs, image, video and audio generation, transcription and document parsing) on AMD GPUs it owns and operates in its own data centers. Developers call an OpenAI-compatible REST API with prepaid credits, launch On-Demand or Dedicated GPU deployments, and train speculative-decoding drafters (SpecFoundry) and decision models (DecisionFoundry). Backed by SignalFire; Sciforium Corporation is based in San Francisco.
image: https://cdn.prod.website-files.com/69983d45217658e64b234512/69d83f0e890fe8fe36b3911c_og-share-2.png
jsonld:
- class_count: 2
  name: Sciforium Context
  property_count: 3
  slug: sciforium-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.sciforium.com over streamable HTTP; 3 tools listed.
  name: Sciforium Docs MCP
  slug: sciforium-docs-mcp
modified: '2026-12-23'
name: Sciforium
nav: Providers
network: true
overview: 'Sciforium publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Chat Completions API, and 1 more. Tagged areas include Company, Artificial Intelligence, Inference, Generative AI, and GPU Cloud.


  The Sciforium catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sciforium''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 31 more developer resources.'
plans:
- name: Sciforium Plans Pricing
  plan_count: 3
  slug: sciforium-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 3
  name: Sciforium Rate Limits
  slug: sciforium-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Sciforium API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: sciforium-rules
score:
  band: strong
  composite: 55.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.15
      facet: regulatory
      mean: 17.9
      score: 32.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.55
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 24.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 55.6
    developer_ergonomics: 64.5
    discoverability: 80.0
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 32.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Sciforium Authentication
  slug: sciforium-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Sciforium Domain Security
  slug: sciforium-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: sciforium-chat-completion
  slug: sciforium-chat-completion
  url: https://artifacts.apis.io/sciforium/skills/sciforium-chat-completion.md
slug: sciforium
tags:
- Company
- Artificial Intelligence
- Inference
- Generative AI
- GPU Cloud
- OpenAI-Compatible
- Machine Learning
website: https://sciforium.com/
---
