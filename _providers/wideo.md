---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Wideo Agentic Access
  operation_count: 4
  slug: wideo-agentic-access
  summary_line: 4 operations · 3 acting
api_count: 1
apis:
- baseURL: https://automationapi.wideo.co
  baseurl_source: declared
  description: Legacy variable replace and single-video encode flow
  name: Wideo Automation API
  phrasing_intents:
  - id: replaceVariables
    intent: Replace variables in a template
    question: How do I fill a template's placeholders with my own text before encoding it?
  - id: encodeVideo
    intent: Encode a video from a replace object
    question: How do I turn a replace object into a finished MP4 video?
  phrasing_ops: 2
  slug: wideo-automation-api
- baseURL: https://automationapi.wideo.co
  baseurl_source: declared
  description: Batch video rendering from a template and a set of variable objects
  name: Wideo Batch API
  phrasing_intents:
  - id: createBatch
    intent: Render many videos from a template
    question: How do I generate a batch of videos from a template with different variable data?
  - id: getBatch
    intent: Check a rendering batch's status
    question: Has my rendering batch finished yet?
  phrasing_ops: 2
  slug: wideo-batch-api
artifact_total: 15
asyncapis:
- description: ''
  name: Wideo Events Asyncapi
  slug: wideo-events-asyncapi
collections:
- collection_type: open
  name: Wideo Video Automation API
  slug: open-wideo-automation-api
- collection_type: open
  name: Wideo Video Automation Batch API
  slug: open-wideo-batch-api
common:
- group: agent
  href: https://artifacts.apis.io/wideo/agentic-access/wideo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wideo-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/wideo/conventions/wideo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wideo-conventions.yml
- group: design
  href: https://artifacts.apis.io/wideo/asyncapi/wideo-events-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/wideo-events-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/wideo/mcp/wideo-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/wideo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/wideo/llms/wideo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wideo-llms.txt
- group: other
  href: https://artifacts.apis.io/wideo/overlays/wideo-automation-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wideo-automation-overlay.yaml
- group: other
  href: https://artifacts.apis.io/wideo/overlays/wideo-batch-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wideo-batch-overlay.yaml
- group: build
  href: https://artifacts.apis.io/wideo/mcp/wideo-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/wideo-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/wideo/packages/wideo-packages.yml
  title: ''
  type: Packages
  url: packages/wideo-packages.yml
- group: design
  href: https://artifacts.apis.io/wideo/errors/wideo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wideo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wideo/lifecycle/wideo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wideo-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.wideo.co/
- group: design
  href: https://artifacts.apis.io/wideo/conformance/wideo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wideo-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/wideo/plans/wideo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wideo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wideo/rate-limits/wideo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wideo-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/wideo/data-model/wideo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wideo-data-model.yml
- group: agent
  href: https://artifacts.apis.io/wideo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/wideo/security/wideo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wideo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wideo/authentication/wideo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wideo-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://wideo.co
- group: start
  title: ''
  type: DeveloperPortal
  url: https://wideo.co/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://wideo.co/api/
- group: docs
  title: ''
  type: Documentation
  url: https://wideo.co/api-documentation/
- group: docs
  title: ''
  type: APIReference
  url: https://wideo.co/api-documentation/
- group: commercial
  title: ''
  type: Pricing
  url: https://wideo.co/pricing-guide/
- group: company
  title: ''
  type: Blog
  url: https://wideo.co/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.wideo.co/hc/en-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.wideo.co/hc/en-us
- group: start
  title: ''
  type: SignUp
  url: https://app.wideo.co/en/createAccount/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wideo.co/terms-and-conditions-wideo/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wideo.co/wideo-privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/wideo/terms/wideo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wideo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wideo/privacy/wideo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wideo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wideo/eligibility/wideo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wideo-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/wideo/data-license/wideo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wideo-data-license.yml
created: '2026-07-17'
description: 'Wideo is an online video creation and automation platform that lets teams produce animated videos, presentations, and marketing content from drag-and-drop templates and AI tools. For developers, Wideo publishes a Video Automation API that renders finished MP4 videos at scale: a rendering batch is created from a reusable template plus a list of per-video variable objects, rendering runs asynchronously, and completion is delivered via a webhook callback and pollable batch status returning signed video and preview URLs. A legacy replace/encode flow supports single-video generation. Wideo also offers a white-label video API for embedding video creation into other products. Wideo was surfaced as a portfolio company of 500 Global.'
finops:
- has_sources: true
  method: derived
  name: Wideo Finops
  primary_unit: user
  service_category: ''
  slug: wideo-finops
  template: false
image: https://wideo.co/wp-content/uploads/2017/12/logo.png
layout: provider
modified: '2026-08-13'
name: Wideo
nav: Providers
network: true
overview: 'Wideo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Automation API and Batch API. Tagged areas include Company, Video, Video Automation, Content Creation, and Media.


  The Wideo catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Wideo''s developer surface includes authentication, getting-started guide, documentation, API reference, pricing, engineering blog, support, and 28 more developer resources.'
plans:
- name: Wideo Plans Pricing
  plan_count: 8
  slug: wideo-plans-pricing
- name: Wideo Price Estimates
  plan_count: 0
  slug: wideo-price-estimates
random_paper: 16
rate_limits:
- limit_count: 0
  name: Wideo Rate Limits
  slug: wideo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Wideo API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: wideo-rules
score:
  band: strong
  composite: 54.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.45
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 58.5
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 54.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wideo/wideo-2026-08-17T082920.png
security:
- kind: authentication
  name: Wideo Authentication
  slug: wideo-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Wideo Domain Security
  slug: wideo-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Generate videos in bulk with Wideo
  slug: wideo-batch-video-generation
  url: https://artifacts.apis.io/wideo/skills/wideo-batch-video-generation.md
- name: Render a single video with the legacy Wideo replace/encode flow
  slug: wideo-legacy-replace-and-encode
  url: https://artifacts.apis.io/wideo/skills/wideo-legacy-replace-and-encode.md
slug: wideo
tags:
- Company
- Video
- Video Automation
- Content Creation
- Media
- Marketing
- Templates
- No-Code
website: https://wideo.co
---
