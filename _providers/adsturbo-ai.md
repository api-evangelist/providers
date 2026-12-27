---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 1
  name: AdsTurbo Agentic Access
  operation_count: 35
  slug: adsturbo-ai-agentic-access
  summary_line: 35 operations · 29 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://adsturbo.ai/klian/novartapi
  baseurl_source: declared
  description: AdClone video recreation
  name: AdsTurbo Ad Clone API
  slug: adsturbo-ai-adclone-api
- baseURL: https://adsturbo.ai/klian/novartapi
  baseurl_source: declared
  description: AdClone video recreation (v2beta, editable draft flow)
  name: AdsTurbo AdClone (v2beta) API
  slug: adsturbo-ai-adclone-v2beta-api
- baseURL: https://adsturbo.ai/klian/novartapi
  baseurl_source: declared
  description: System actor workflows
  name: AdsTurbo AI Actor API
  slug: adsturbo-ai-aiactor-api
- baseURL: https://adsturbo.ai/klian/novartapi
  baseurl_source: declared
  description: Image creation and editing
  name: AdsTurbo Image API
  slug: adsturbo-ai-image-api
- baseURL: https://adsturbo.ai/klian/novartapi
  baseurl_source: declared
  description: Image tools (v2beta)
  name: AdsTurbo Image (v2beta) API
  slug: adsturbo-ai-image-v2beta-api
- baseURL: https://adsturbo.ai/klian/novartapi
  baseurl_source: declared
  description: Custom Persona workflows
  name: AdsTurbo Persona API
  slug: adsturbo-ai-persona-api
- baseURL: https://adsturbo.ai/klian/novartapi
  baseurl_source: declared
  description: Video generation and editing tools
  name: AdsTurbo Video API
  slug: adsturbo-ai-video-api
- baseURL: https://adsturbo.ai/klian/novartapi
  baseurl_source: declared
  description: Video tools (v2beta)
  name: AdsTurbo Video (v2beta) API
  slug: adsturbo-ai-video-v2beta-api
- baseURL: https://adsturbo.ai/klian/novartapi
  baseurl_source: declared
  description: Async task status
  name: AdsTurbo Work API
  slug: adsturbo-ai-work-api
artifact_total: 40
common:
- group: other
  href: https://artifacts.apis.io/adsturbo-ai/capabilities/adsturbo-ai-capability-edges.yml
  title: AdsTurbo Business Capability Map
  type: CapabilityMap
  url: capabilities/adsturbo-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/adsturbo-ai/agentic-access/adsturbo-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/adsturbo-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/adsturbo-ai/plans/adsturbo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adsturbo-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/adsturbo-ai/rules/adsturbo-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/adsturbo-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/adsturbo-ai/json-ld/adsturbo-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/adsturbo-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/adsturbo-ai/vocabulary/adsturbo-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/adsturbo-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/adsturbo-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/adsturbo-ai/data-model/adsturbo-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/adsturbo-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/adsturbo-ai/conventions/adsturbo-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/adsturbo-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/adsturbo-ai/conventions/adsturbo-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/adsturbo-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/adsturbo-ai/authentication/adsturbo-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adsturbo-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/adsturbo-ai/conformance/adsturbo-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adsturbo-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/adsturbo-ai/llms/adsturbo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adsturbo-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/adsturbo-ai/well-known/adsturbo-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adsturbo-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/adsturbo-ai/hosts/adsturbo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adsturbo-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/adsturbo-ai/packages/adsturbo-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/adsturbo-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/adsturbo-ai/packages/adsturbo-ai-packages.yml
  title: ''
  type: Packages
  url: packages/adsturbo-ai-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://doc.adsturbo.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AdsTurbo
- group: auth
  href: https://artifacts.apis.io/adsturbo-ai/security/adsturbo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adsturbo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adsturbo.ai/
- group: company
  title: ''
  type: Blog
  url: https://adsturbo.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://adsturbo.ai/open-api
- group: commercial
  title: ''
  type: Pricing
  url: https://adsturbo.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://adsturbo.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adsturbo.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://adsturbo.ai/contact
- group: commercial
  href: https://artifacts.apis.io/adsturbo-ai/terms/adsturbo-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adsturbo-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adsturbo-ai/privacy/adsturbo-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adsturbo-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/adsturbo-ai/eligibility/adsturbo-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/adsturbo-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/adsturbo-ai/data-license/adsturbo-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/adsturbo-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/adsturbo/skill-adsturbo
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/adsturbo/claude-plugin
created: '2026-10-31'
description: AdsTurbo is an AI‑powered video ad generation platform that enables businesses to create high‑converting UGC ads, perform face‑swap, lip‑sync, and multilingual video translation in minutes. The service offers image generation, persona creation, ad cloning, and a suite of video editing tools, all accessible via a REST API. It supports batch processing, async job tracking, and webhook callbacks, targeting e‑commerce brands, agencies, and growth teams seeking scalable creative production.
finops:
- has_sources: true
  method: derived
  name: AdsTurbo Finops
  primary_unit: ''
  service_category: ''
  slug: adsturbo-ai-finops
  template: true
image: https://adsturbo.ai/og-image.png
json_schemas:
- name: ApiSuccessOpenAdCloneAnalyzeEnt
  property_count: 3
  slug: adsturbo-ai-api-success-open-ad-clone-analyze-ent
- name: ApiSuccessOpenBatchWorkEnt
  property_count: 3
  slug: adsturbo-ai-api-success-open-batch-work-ent
- name: ApiSuccessOpenPersonaDeleteEnt
  property_count: 3
  slug: adsturbo-ai-api-success-open-persona-delete-ent
- name: ApiSuccessOpenPersonaEnt
  property_count: 3
  slug: adsturbo-ai-api-success-open-persona-ent
- name: ApiSuccessOpenPersonalListEnt
  property_count: 3
  slug: adsturbo-ai-api-success-open-personal-list-ent
- name: ApiSuccessOpenWorkEnt
  property_count: 3
  slug: adsturbo-ai-api-success-open-work-ent
- name: ImageCreateBody
  property_count: 9
  slug: adsturbo-ai-image-create-body
- name: OpenAdCloneAnalyzeBody
  property_count: 3
  slug: adsturbo-ai-open-ad-clone-analyze-body
- name: OpenAdCloneCreateBody
  property_count: 6
  slug: adsturbo-ai-open-ad-clone-create-body
- name: OpenAdCloneGenerateBody
  property_count: 5
  slug: adsturbo-ai-open-ad-clone-generate-body
- name: OpenAiActorListBody
  property_count: 10
  slug: adsturbo-ai-open-ai-actor-list-body
- name: OpenAiActorPerformBody
  property_count: 9
  slug: adsturbo-ai-open-ai-actor-perform-body
- name: OpenBatchGetWorkStatusBody
  property_count: 1
  slug: adsturbo-ai-open-batch-get-work-status-body
- name: OpenGetWorkStatusBody
  property_count: 1
  slug: adsturbo-ai-open-get-work-status-body
- name: OpenImageEcommerceBody
  property_count: 10
  slug: adsturbo-ai-open-image-ecommerce-body
- name: OpenPersonaCreateBody
  property_count: 4
  slug: adsturbo-ai-open-persona-create-body
- name: OpenPersonalListBody
  property_count: 2
  slug: adsturbo-ai-open-personal-list-body
- name: OpenVideoEnhanceV2Body
  property_count: 7
  slug: adsturbo-ai-open-video-enhance-v2-body
- name: OpenVideoExtendBody
  property_count: 9
  slug: adsturbo-ai-open-video-extend-body
- name: OpenVideoGenerateBody
  property_count: 12
  slug: adsturbo-ai-open-video-generate-body
- name: OpenVideoMagicEraserBody
  property_count: 6
  slug: adsturbo-ai-open-video-magic-eraser-body
jsonld:
- class_count: 74
  name: Adsturbo Ai Context
  property_count: 152
  slug: adsturbo-ai-context
layout: provider
modified: '2026-10-31'
name: AdsTurbo
nav: Providers
network: true
overview: 'AdsTurbo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Ad Clone API, AdClone (v2beta) API, AI Actor API, and 6 more. Tagged areas include Artificial Intelligence, Video Ads, E-Commerce, Marketing, and Automation.


  The AdsTurbo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AdsTurbo''s developer surface includes authentication, API reference, engineering blog, documentation, pricing, support, and 27 more developer resources.'
plans:
- name: AdsTurbo Plans Pricing
  plan_count: 4
  slug: adsturbo-ai-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: AdsTurbo Rate Limits
  slug: adsturbo-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: AdsTurbo API Rules
  rule_count: 14
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 0
  slug: adsturbo-ai-rules
score:
  band: developing
  composite: 48.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.05
  coverage:
    artifact_dirs: 37
    catalog_earned: 74.0
    catalog_earned_first_party: 12.0
    catalog_gap: 41.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 19.7
    contract_quality: 68.4
    developer_ergonomics: 41.2
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/adsturbo-ai/adsturbo-ai-2026-12-08T091245.png
security:
- kind: authentication
  name: AdsTurbo Authentication
  slug: adsturbo-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AdsTurbo Domain Security
  slug: adsturbo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: ai-actor-list
  slug: adsturbo-ai-ai-actor-list
  url: https://artifacts.apis.io/adsturbo-ai/skills/adsturbo-ai-ai-actor-list.md
- name: image-create
  slug: adsturbo-ai-image-create
  url: https://artifacts.apis.io/adsturbo-ai/skills/adsturbo-ai-image-create.md
slug: adsturbo-ai
tags:
- Artificial Intelligence
- Video Ads
- E-Commerce
- Marketing
- Automation
website: https://adsturbo.ai/
---
