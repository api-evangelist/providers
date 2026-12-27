---
access_model:
  confidence: medium
  label: Onboarding required
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://platform.gist.ai/docs/gist-content-api
  - https://platform.gist.ai/docs/about-gist-services
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Publisher ingest API for the Gist Content Network. Lets publisher partners push articles to ProRata in real time (`POST /ingest/article`) or in bulk for archival backfill (`POST /ingest/multiple_artic
  name: Gist Content API
  slug: gist-content-api
- description: Advertising delivery surface for Gist Ads. Publishers load the `adtag.js` bundle from tp-at.prorata.ai and call `window.prtag.defineSlot({id, api_key, url, geo}, slotId, sizes, adTypes)` to request co
  name: Gist Ads Ad Tag and Display Ad API
  slug: gist-ads-ad-tag-and-display-ad-api
- baseURL: https://api.gist.ai
  baseurl_source: declared
  description: The Chat API from Gist — 5 operation(s) for chat.
  name: Gist Chat API
  slug: gist-chat-api
- baseURL: https://api.gist.ai
  baseurl_source: declared
  description: The Health API from Gist — 1 operation(s) for health.
  name: Gist Health API
  slug: gist-health-api
- baseURL: https://api.gist.ai
  baseurl_source: declared
  description: The Publishers API from Gist — 2 operation(s) for publishers.
  name: Gist Publishers API
  slug: gist-publishers-api
- baseURL: https://api.gist.ai
  baseurl_source: declared
  description: The Questions API from Gist — 2 operation(s) for questions.
  name: Gist Questions API
  slug: gist-questions-api
- baseURL: https://api.gist.ai
  baseurl_source: declared
  description: The Root API from Gist — 1 operation(s) for root.
  name: Gist Root API
  slug: gist-root-api
- baseURL: https://api.gist.ai
  baseurl_source: declared
  description: The Summaries API from Gist — 2 operation(s) for summaries.
  name: Gist Summaries API
  slug: gist-summaries-api
- baseURL: https://api.gist.ai
  baseurl_source: declared
  description: The Threads API from Gist — 2 operation(s) for threads.
  name: Gist Threads API
  slug: gist-threads-api
artifact_total: 23
collections:
- collection_type: open
  name: Prorata API Service
  slug: open-gist-answers-api
common:
- group: other
  href: https://artifacts.apis.io/gist/capabilities/gist-capability-edges.yml
  title: Gist Business Capability Map
  type: CapabilityMap
  url: capabilities/gist-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://gist.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.gist.ai/docs/about-gist-services
- group: docs
  title: ''
  type: Documentation
  url: https://platform.gist.ai/docs/about-gist-services
- group: docs
  title: ''
  type: APIReference
  url: https://platform.gist.ai/reference/get_v1-health
- group: start
  title: ''
  type: GettingStarted
  url: https://platform.gist.ai/docs/quick-start-using-widgets
- group: company
  title: ''
  type: Blog
  url: https://gist.ai/get-the-gist
- group: operate
  title: ''
  type: Support
  url: https://gist.ai/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Prorata-ai
- group: start
  title: ''
  type: Login
  url: https://console.gist.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gist.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gist.ai/terms-of-use
- group: agent
  href: https://artifacts.apis.io/gist/llms/gist-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gist-llms.txt
- group: build
  href: https://artifacts.apis.io/gist/packages/gist-packages.yml
  title: ''
  type: Packages
  url: packages/gist-packages.yml
- group: build
  href: https://artifacts.apis.io/gist/packages/gist-packages.yml
  title: ''
  type: SDKs
  url: packages/gist-packages.yml
- group: design
  href: https://artifacts.apis.io/gist/components/gist-components.yml
  title: ''
  type: Components
  url: components/gist-components.yml
- group: start
  href: https://artifacts.apis.io/gist/sandbox/gist-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/gist-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/gist/authentication/gist-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gist-authentication.yml
- group: design
  href: https://artifacts.apis.io/gist/conventions/gist-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gist-conventions.yml
- group: design
  href: https://artifacts.apis.io/gist/errors/gist-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gist-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/gist/rate-limits/gist-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gist-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gist/plans/gist-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gist-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gist/lifecycle/gist-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gist-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gist/conformance/gist-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gist-conformance.yml
- group: design
  href: https://artifacts.apis.io/gist/data-model/gist-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gist-data-model.yml
- group: docs
  href: https://artifacts.apis.io/gist/json-schema/gist-attribution-extension.json
  title: ''
  type: JSONSchema
  url: json-schema/gist-attribution-extension.json
- group: agent
  href: https://artifacts.apis.io/gist/mcp/gist-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/gist-mcp.yml
- group: build
  href: https://artifacts.apis.io/gist/mcp/gist-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/gist-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/gist/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/gist/overlays/gist-answers-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gist-answers-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/gist/security/gist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gist-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/gist/terms/gist-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gist-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gist/privacy/gist-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gist-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gist/eligibility/gist-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gist-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gist/ai-preferences/gist-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gist-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gist/data-license/gist-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gist-data-license.yml
created: '2026-07-17'
description: 'Gist is an AI brand-visibility, answer-engine and content-monetization platform built by ProRata (founded 2024) that helps publishers and advertisers stay visible, measurable and monetizable inside generative AI experiences. It ships three products: Gist GEO (generative engine optimization for consistent organic visibility in AI answers), Gist Ads (paid brand amplification placed directly in AI search surfaces, with native iOS and Android ad SDKs and a publisher ad tag), and Gist Answers (an embeddable, publisher-backed AI answer engine for on-site engagement and monetization). Behind those products sits a real developer surface documented at the Gist Developer Hub: the Prorata API Service (chat, streaming completions, citations, per-source attribution, threads, recommended and related questions, publisher management and document summarization) at api.gist.ai, the Gist Content API for publisher article ingestion, the Gist Content Network crawler and CMS/RSS ingestion paths,
  and the gist-chat-widget web component distributed from cdn.gist.ai. Gist positions itself as turning AI from a black box into a measurable, actionable channel for brands and content owners, with fair attribution and a 50/50 publisher revenue share as the stated basis of the model.'
finops:
- has_sources: true
  method: derived
  name: Gist Finops
  primary_unit: ''
  service_category: ''
  slug: gist-finops
  template: true
image: https://cdn.prod.website-files.com/69b4128468609a447fd7dd25/6a05c44830dff65379b10594_512x512.png
json_schemas:
- name: Fractional Attribution Extension - definitions
  property_count: 0
  slug: gist-attribution-extension
- name: Fractional Attribution Standalone Report
  property_count: 7
  slug: gist-attribution-report
- name: Content Telemetry Session with Fractional Attribution (strict)
  property_count: 1
  slug: gist-attribution-session-strict
layout: provider
modified: '2026-08-12'
name: Gist
nav: Providers
network: true
overview: 'Gist publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Chat API, Health API, Publishers API, and 6 more. Tagged areas include Company, Artificial Intelligence, Generative AI, Advertising, and Marketing.


  The Gist catalog on APIs.io includes 1 Spectral governance ruleset.


  Gist''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, sandbox, authentication, and 29 more developer resources.'
plans:
- name: Gist Plans Pricing
  plan_count: 0
  slug: gist-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: Gist Rate Limits
  slug: gist-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Gist API Rules
  rule_count: 56
  severity_counts:
    error: 47
    hint: 0
    info: 7
    warn: 2
  slug: gist-rules
score:
  band: developing
  composite: 46.3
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
    base: 46.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.3
  coverage:
    artifact_dirs: 38
    catalog_earned: 44.5
    catalog_earned_first_party: 8.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 49.6
    developer_ergonomics: 71.5
    discoverability: 64.3
    operational_transparency: 23.8
  previous_composite: 46.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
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
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gist/gist-2026-07-25T215832.png
security:
- kind: authentication
  name: Gist Authentication
  slug: gist-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Gist Domain Security
  slug: gist-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Ask Gist Answers and read the attribution
  slug: gist-ask-and-attribute
  url: https://artifacts.apis.io/gist/skills/gist-ask-and-attribute.md
- name: Embed the Gist Answers widget on a publisher site
  slug: gist-embed-answers-widget
  url: https://artifacts.apis.io/gist/skills/gist-embed-answers-widget.md
- name: Push publisher content into the Gist Content Network
  slug: gist-ingest-publisher-content
  url: https://artifacts.apis.io/gist/skills/gist-ingest-publisher-content.md
- name: Summarize an authorized publisher URL
  slug: gist-summarize-publisher-url
  url: https://artifacts.apis.io/gist/skills/gist-summarize-publisher-url.md
slug: gist
tags:
- Company
- Artificial Intelligence
- Generative AI
- Advertising
- Marketing
- Brand Visibility
- Publishers
- Search
- Content
- Answer Engine
- Attribution
- Content Licensing
- Media
- RAG
- AdTech
website: https://gist.ai
---
