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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: AutoShort Agentic Access
  operation_count: 22
  slug: autoshort-org-agentic-access
  summary_line: 22 operations · 10 acting
api_count: 1
apis:
- baseURL: https://autoshort.org
  baseurl_source: declared
  description: Credits, usage and plan.
  name: AutoShort Account API
  slug: autoshort-org-account-api
- baseURL: https://autoshort.org
  baseurl_source: declared
  description: Valid option values.
  name: AutoShort Catalog API
  slug: autoshort-org-catalog-api
- baseURL: https://autoshort.org
  baseurl_source: declared
  description: 'Director mode: agree the script before paying for a render.'
  name: AutoShort Drafts API
  slug: autoshort-org-drafts-api
- baseURL: https://autoshort.org
  baseurl_source: declared
  description: AI motion clips (only when enabled on the server).
  name: AutoShort Motion API
  slug: autoshort-org-motion-api
- baseURL: https://autoshort.org
  baseurl_source: declared
  description: 'No account: pay one video per call in USDC with x402 (only when enabled on the server).'
  name: AutoShort Pay per call (x402) API
  slug: autoshort-org-pay-per-call-x402-api
- baseURL: https://autoshort.org
  baseurl_source: declared
  description: How your own posted Shorts performed.
  name: AutoShort Series API
  slug: autoshort-org-series-api
- baseURL: https://autoshort.org
  baseurl_source: declared
  description: Create, read and delete videos.
  name: AutoShort Videos API
  slug: autoshort-org-videos-api
- baseURL: https://autoshort.org
  baseurl_source: declared
  description: Signed callbacks for video.completed / video.failed.
  name: AutoShort Webhooks API
  slug: autoshort-org-webhooks-api
artifact_total: 30
common:
- group: other
  href: https://artifacts.apis.io/autoshort-org/capabilities/autoshort-org-capability-edges.yml
  title: AutoShort Business Capability Map
  type: CapabilityMap
  url: capabilities/autoshort-org-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/autoshort-org/agentic-access/autoshort-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/autoshort-org-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/autoshort-org/plans/autoshort-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/autoshort-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/autoshort-org/rules/autoshort-org-rules.yml
  title: ''
  type: Spectral
  url: rules/autoshort-org-rules.yml
- group: design
  href: https://artifacts.apis.io/autoshort-org/json-ld/autoshort-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/autoshort-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/autoshort-org/vocabulary/autoshort-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/autoshort-org-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/autoshort-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/autoshort-org/data-model/autoshort-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/autoshort-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/autoshort-org/conventions/autoshort-org-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/autoshort-org-conventions.yml
- group: design
  href: https://artifacts.apis.io/autoshort-org/conventions/autoshort-org-conventions.yml
  title: ''
  type: Conventions
  url: conventions/autoshort-org-conventions.yml
- group: auth
  href: https://artifacts.apis.io/autoshort-org/authentication/autoshort-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/autoshort-org-authentication.yml
- group: design
  href: https://artifacts.apis.io/autoshort-org/errors/autoshort-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/autoshort-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/autoshort-org/conformance/autoshort-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/autoshort-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/autoshort-org/llms/autoshort-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autoshort-org-llms.txt
- group: build
  href: https://artifacts.apis.io/autoshort-org/mcp/autoshort-org-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/autoshort-org-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/autoshort-org/mcp/autoshort-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/autoshort-org-mcp.yml
- group: agent
  href: https://artifacts.apis.io/autoshort-org/well-known/autoshort-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/autoshort-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/autoshort-org/hosts/autoshort-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autoshort-org-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://autoshort.org/en/login
- group: start
  title: ''
  type: GettingStarted
  url: https://autoshort.org/en/dashboard/connect-ai
- group: docs
  title: ''
  type: APIReference
  url: https://autoshort.org/en/developers
- group: auth
  href: https://artifacts.apis.io/autoshort-org/security/autoshort-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autoshort-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://autoshort.org/
- group: commercial
  title: ''
  type: Pricing
  url: https://autoshort.org/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://autoshort.org/en/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://autoshort.org/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://autoshort.org/en/privacy
- group: operate
  title: ''
  type: Support
  url: https://autoshort.org/en/support
- group: commercial
  href: https://artifacts.apis.io/autoshort-org/terms/autoshort-org-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/autoshort-org-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/autoshort-org/privacy/autoshort-org-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/autoshort-org-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/autoshort-org/eligibility/autoshort-org-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/autoshort-org-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/autoshort-org/ai-preferences/autoshort-org-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/autoshort-org-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/autoshort-org/data-license/autoshort-org-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/autoshort-org-data-license.yml
created: '2026-11-02'
description: AutoShort enables creators to generate faceless AI Shorts for YouTube and TikTok without filming. It offers AI‑written scripts, voice‑over, captions and scene generation, posting automatically to YouTube. Users can start with a 3‑day trial for $5, then choose plans from $19/month, with the ability to cancel anytime.
finops:
- has_sources: true
  method: derived
  name: AutoShort Finops
  primary_unit: ''
  service_category: ''
  slug: autoshort-org-finops
  template: true
image: https://autoshort.org/api/og?title=AutoShort%20%E2%80%94%20Make%20Faceless%20AI%20Shorts%20Without%20Filming&subtitle=Turn%20a%20niche%20into%20faceless%20Shorts%20that%20grow%20your%20channel%3A%20AI%20script%2C%20voiceover%2C%20captions%20and%20scenes%20in%20minutes.%20Posts%20to%20YouTube%20automatically.
json_schemas:
- name: CreateMotionClipRequest
  property_count: 7
  slug: autoshort-org-create-motion-clip-request
- name: CreateVideoRequest
  property_count: 9
  slug: autoshort-org-create-video-request
- name: CreateWebhookRequest
  property_count: 3
  slug: autoshort-org-create-webhook-request
- name: CreditBalance
  property_count: 4
  slug: autoshort-org-credit-balance
- name: DraftView
  property_count: 13
  slug: autoshort-org-draft-view
- name: OptionsResponse
  property_count: 4
  slug: autoshort-org-options-response
- name: SeriesPerformanceReport
  property_count: 4
  slug: autoshort-org-series-performance-report
- name: Subscription
  property_count: 5
  slug: autoshort-org-subscription
- name: UpdateDraftRequest
  property_count: 9
  slug: autoshort-org-update-draft-request
- name: UsageStats
  property_count: 3
  slug: autoshort-org-usage-stats
- name: VideoDetail
  property_count: 22
  slug: autoshort-org-video-detail
- name: Webhook
  property_count: 11
  slug: autoshort-org-webhook
- name: X402VideoRequest
  property_count: 5
  slug: autoshort-org-x402-video-request
jsonld:
- class_count: 26
  name: Autoshort Org Context
  property_count: 115
  slug: autoshort-org-context
layout: provider
mcp_servers:
- description: Remote MCP server at autoshort.org.
  name: AutoShort MCP Server
  slug: autoshort-org-mcp-yml
modified: '2026-11-02'
name: AutoShort
nav: Providers
network: true
overview: 'AutoShort publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Catalog API, Drafts API, and 5 more. Tagged areas include Artificial Intelligence, Video Generation, YouTube Shorts, Automation, and Faceless Content.


  The AutoShort catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AutoShort''s developer surface includes authentication, getting-started guide, API reference, pricing, engineering blog, support, and 27 more developer resources.'
plans:
- name: AutoShort Plans Pricing
  plan_count: 8
  slug: autoshort-org-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: AutoShort API Rules
  rule_count: 68
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 9
  slug: autoshort-org-rules
score:
  band: developing
  composite: 51.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 17.9
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.7
  coverage:
    artifact_dirs: 38
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 73.3
    developer_ergonomics: 43.5
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.7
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/autoshort-org/autoshort-org-2026-12-08T193427.png
security:
- kind: authentication
  name: AutoShort Authentication
  slug: autoshort-org-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AutoShort Domain Security
  slug: autoshort-org-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: generate-video
  slug: autoshort-org-generate-video
  url: https://artifacts.apis.io/autoshort-org/skills/autoshort-org-generate-video.md
slug: autoshort-org
tags:
- Artificial Intelligence
- Video Generation
- YouTube Shorts
- Automation
- Faceless Content
website: https://autoshort.org/
---
