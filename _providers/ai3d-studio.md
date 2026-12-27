---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: AI3D Studio Agentic Access
  operation_count: 11
  slug: ai3d-studio-agentic-access
  summary_line: 11 operations · 5 acting
api_count: 1
apis:
- baseURL: https://ai3d.studio/v1
  baseurl_source: declared
  description: The Batches API from AI3D Studio — 3 operation(s) for batches.
  name: AI3D Studio Batches API
  slug: ai3d-studio-batches-api
- baseURL: https://ai3d.studio/v1
  baseurl_source: declared
  description: The Capabilities API from AI3D Studio — 1 operation(s) for capabilities.
  name: AI3D Studio Capabilities API
  slug: ai3d-studio-capabilities-api
- baseURL: https://ai3d.studio/v1
  baseurl_source: declared
  description: The Generate API from AI3D Studio — 1 operation(s) for generate.
  name: AI3D Studio Generate API
  slug: ai3d-studio-generate-api
- baseURL: https://ai3d.studio/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from AI3D Studio — 1 operation(s) for health.
  name: AI3D Studio Health API
  slug: ai3d-studio-health-api
- baseURL: https://ai3d.studio/v1
  baseurl_source: declared
  description: The Me API from AI3D Studio — 1 operation(s) for me.
  name: AI3D Studio Me API
  slug: ai3d-studio-me-api
- baseURL: https://ai3d.studio/v1
  baseurl_source: declared
  description: The Quote API from AI3D Studio — 1 operation(s) for quote.
  name: AI3D Studio Quote API
  slug: ai3d-studio-quote-api
- baseURL: https://ai3d.studio/v1
  baseurl_source: declared
  description: The Tools API from AI3D Studio — 1 operation(s) for tools.
  name: AI3D Studio Tools API
  slug: ai3d-studio-tools-api
- baseURL: https://ai3d.studio/v1
  baseurl_source: declared
  description: The Workflows API from AI3D Studio — 1 operation(s) for workflows.
  name: AI3D Studio Workflows API
  slug: ai3d-studio-workflows-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/ai3d-studio/capabilities/ai3d-studio-capability-edges.yml
  title: AI3D Studio Business Capability Map
  type: CapabilityMap
  url: capabilities/ai3d-studio-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ai3d-studio/agentic-access/ai3d-studio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ai3d-studio-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ai3d-studio/plans/ai3d-studio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ai3d-studio-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ai3d-studio/rules/ai3d-studio-rules.yml
  title: ''
  type: Spectral
  url: rules/ai3d-studio-rules.yml
- group: design
  href: https://artifacts.apis.io/ai3d-studio/json-ld/ai3d-studio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ai3d-studio-context.jsonld
- group: design
  href: https://artifacts.apis.io/ai3d-studio/vocabulary/ai3d-studio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ai3d-studio-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ai3d-studio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ai3d-studio/data-model/ai3d-studio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ai3d-studio-data-model.yml
- group: design
  href: https://artifacts.apis.io/ai3d-studio/errors/ai3d-studio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ai3d-studio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ai3d-studio/conformance/ai3d-studio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ai3d-studio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ai3d-studio/llms/ai3d-studio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ai3d-studio-llms.txt
- group: agent
  href: https://artifacts.apis.io/ai3d-studio/well-known/ai3d-studio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ai3d-studio-well-known.yml
- group: other
  href: https://artifacts.apis.io/ai3d-studio/hosts/ai3d-studio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ai3d-studio-hosts.yml
- group: other
  href: https://artifacts.apis.io/ai3d-studio/vendors/ai3d-studio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ai3d-studio-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ai3d.studio/developers
- group: auth
  href: https://artifacts.apis.io/ai3d-studio/security/ai3d-studio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ai3d-studio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ai3d.studio/
- group: docs
  title: ''
  type: Documentation
  url: https://ai3d.studio/docs
- group: docs
  title: ''
  type: APIReference
  url: https://ai3d.studio/docs/teams-and-api
- group: start
  title: ''
  type: GettingStarted
  url: https://ai3d.studio/docs/image-to-3d
- group: operate
  title: ''
  type: Support
  url: https://ai3d.studio/support
- group: commercial
  title: ''
  type: Pricing
  url: https://ai3d.studio/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ai3d.studio/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ai3d.studio/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/ai3d-studio/terms/ai3d-studio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ai3d-studio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ai3d-studio/privacy/ai3d-studio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ai3d-studio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ai3d-studio/eligibility/ai3d-studio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ai3d-studio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ai3d-studio/ai-preferences/ai3d-studio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ai3d-studio-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ai3d-studio/data-license/ai3d-studio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ai3d-studio-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://ai3d.studio/.well-known/agent-skills/index.json
created: '2026-11-01'
description: AI3D Studio provides an AI‑powered 3D generation platform that transforms images, sketches or prompts into high‑quality 3D models in formats such as GLB, FBX, STL and USDZ. Featuring eleven specialized generation models and thirteen post‑processing tools for re‑texturing, rigging and print preparation, the service targets game developers, 3D artists and makers seeking fast, automated creation pipelines.
image: https://cdn.ai3d.studio/ai3d/image/index/hero/stage-poster.webp
json_schemas:
- name: GenerationRequest
  property_count: 7
  slug: ai3d-studio-generation-request
jsonld:
- class_count: 2
  name: Ai3D Studio Context
  property_count: 9
  slug: ai3d-studio-context
layout: provider
modified: '2026-11-01'
name: AI3D Studio
nav: Providers
network: true
overview: 'AI3D Studio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Batches API, Capabilities API, Generate API, and 5 more. Tagged areas include Artificial Intelligence, 3D, Generation, Gaming, and 3D Printing.


  The AI3D Studio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AI3D Studio''s developer surface includes documentation, API reference, getting-started guide, support, pricing, and 25 more developer resources.'
plans:
- name: AI3D Studio Plans Pricing
  plan_count: 2
  slug: ai3d-studio-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: AI3D Studio Rate Limits
  slug: ai3d-studio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: AI3D Studio API Rules
  rule_count: 16
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 3
  slug: ai3d-studio-rules
score:
  band: developing
  composite: 48.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.08
  coverage:
    artifact_dirs: 37
    catalog_earned: 61.2
    catalog_earned_first_party: 8.0
    catalog_gap: 53.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 64.0
    developer_ergonomics: 48.1
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ai3d-studio/ai3d-studio-2026-12-08T092032.png
security:
- kind: authentication
  name: AI3D Studio Authentication
  slug: ai3d-studio-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AI3D Studio Domain Security
  slug: ai3d-studio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: generate
  slug: ai3d-studio-generate
  url: https://artifacts.apis.io/ai3d-studio/skills/ai3d-studio-generate.md
slug: ai3d-studio
tags:
- Artificial Intelligence
- 3D
- Generation
- Gaming
- 3D Printing
- Studio
website: https://ai3d.studio/
---
