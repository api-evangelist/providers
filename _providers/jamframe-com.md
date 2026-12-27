---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_card: false
    agent_skills: false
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 1
  name: JamFrame Agentic Access
  operation_count: 47
  slug: jamframe-com-agentic-access
  summary_line: 47 operations · 22 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.jamframe.com/v1
  baseurl_source: declared
  description: 'Whether AI features are available on this server (`live`, `mock` on a development server without an AI key, or `off`), the models behind each task, the AI credit price list, and the organization''s AI '
  name: JamFrame AI API
  slug: jamframe-com-ai-api
- baseURL: https://api.jamframe.com/v1
  baseurl_source: declared
  description: Test-authentication endpoint used by integrations (e.g. Zapier) to verify an API key and display a human-readable label for the connected workspace.
  name: JamFrame Auth API
  slug: jamframe-com-auth-api
- baseURL: https://api.jamframe.com/v1
  baseurl_source: declared
  description: 'A **design** is a template authored in the JamFrame editor: one or more pages (a carousel, or a post plus a story) whose layers can be filled in through the API. Designs are made and edited in the web'
  name: JamFrame Designs API
  slug: jamframe-com-designs-api
- baseURL: https://api.jamframe.com/v1
  baseurl_source: declared
  description: 'Create templates from Figma frames: the endpoints behind the Figma plugin (see `docs/figma-plugin.md` in the repository). The one way to create designs through the API; they are then rendered like any'
  name: JamFrame Figma import API
  slug: jamframe-com-figma-import-api
- baseURL: https://api.jamframe.com/v1
  baseurl_source: declared
  description: 'A template''s public self-serve form (`/f/<publicId>` in the app), made in the app''s Integrations, API & Forms dialog: anyone with the link fills it in, sees a live preview and downloads the result. No'
  name: JamFrame Public forms API
  slug: jamframe-com-public-forms-api
- baseURL: https://api.jamframe.com/v1
  baseurl_source: declared
  description: 'Anonymous image and PDF URLs, served from the app''s origin (not under `/api/v1`): signed URLs and dynamic URLs. They answer with the file''s bytes; errors are a small JSON body (`PublicUrlError`). Limi'
  name: JamFrame Public URLs API
  slug: jamframe-com-public-urls-api
- baseURL: https://api.jamframe.com/v1
  baseurl_source: declared
  description: 'Render a template into images, a carousel, a PDF or an MP4 video, at its own size or any other (Smart Resize: `response.size` and `response.sizes`). Each render costs 1 credit per image or PDF page, o'
  name: JamFrame Render API
  slug: jamframe-com-render-api
- baseURL: https://api.jamframe.com/v1
  baseurl_source: declared
  description: Sign a render request into a public URL that renders it when opened. The URLs themselves are served at `/r/s/...` (see **Public URLs**).
  name: JamFrame Signed URLs API
  slug: jamframe-com-signed-urls-api
- baseURL: https://api.jamframe.com/v1
  baseurl_source: declared
  description: 'Post renders to connected social accounts (Instagram, Facebook Pages, LinkedIn profiles and pages, X, TikTok, YouTube, Pinterest, Bluesky, and Buffer channels): render a template and post it in one ca'
  name: JamFrame Social API
  slug: jamframe-com-social-api
- baseURL: https://api.jamframe.com/v1
  baseurl_source: declared
  description: Outbound webhooks deliver workspace events (`design.created`, `design.updated`, `design.deleted`, `render.completed`, `render.failed`, `social.post.published`, `social.post.failed`, `workflow.run.comp
  name: JamFrame Webhooks API
  slug: jamframe-com-webhooks-api
- baseURL: https://api.jamframe.com/v1
  baseurl_source: declared
  description: Automations that read rows (Google Sheets, a CSV or XLSX file at a URL, an Airtable view, a Google Drive folder, or an incoming webhook's payload), filter and sort them, render a template per row (nor
  name: JamFrame Workflows API
  slug: jamframe-com-workflows-api
artifact_total: 25
asyncapis:
- description: ''
  name: Jamframe Com Webhooks
  slug: jamframe-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/jamframe-com/capabilities/jamframe-com-capability-edges.yml
  title: JamFrame Business Capability Map
  type: CapabilityMap
  url: capabilities/jamframe-com-capability-edges.yml
- group: operate
  title: ''
  type: Support
  url: https://jamframe.com/support/
- group: agent
  href: https://artifacts.apis.io/jamframe-com/agentic-access/jamframe-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jamframe-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/jamframe-com/rate-limits/jamframe-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jamframe-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jamframe-com/plans/jamframe-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jamframe-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/jamframe-com/rules/jamframe-com-rules.yml
  title: ''
  type: Spectral
  url: rules/jamframe-com-rules.yml
- group: design
  href: https://artifacts.apis.io/jamframe-com/json-ld/jamframe-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jamframe-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/jamframe-com/vocabulary/jamframe-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jamframe-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/jamframe-com/asyncapi/jamframe-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/jamframe-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/jamframe-com/data-model/jamframe-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jamframe-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/jamframe-com/authentication/jamframe-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jamframe-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/jamframe-com/errors/jamframe-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jamframe-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jamframe-com/conformance/jamframe-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jamframe-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jamframe-com/llms/jamframe-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jamframe-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/jamframe-com/well-known/jamframe-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jamframe-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/jamframe-com/hosts/jamframe-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jamframe-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/jamframe-com/vendors/jamframe-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jamframe-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://jamframe.com/integrations/webhooks/
- group: start
  title: ''
  type: GettingStarted
  url: https://jamframe.com/docs/getting-started/
- group: auth
  href: https://artifacts.apis.io/jamframe-com/security/jamframe-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jamframe-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jamframe.com
- group: docs
  title: ''
  type: Documentation
  url: https://app.jamframe.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://jamframe.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://jamframe.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jamframe.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jamframe.com/privacy
created: '2026-11-21'
description: JamFrame provides an AI‑powered platform that lets users design graphics, videos, PDFs and social‑media posts from a single template and then publish them across multiple channels via API. It offers image‑generation, PDF creation, banner and video rendering APIs, plus integrations with tools like Zapier, Make, n8n and popular e‑commerce and CMS platforms. The service targets marketers, designers and developers who need automated, on‑brand content at scale.
image: https://jamframe.com/og/og-default.png
json_schemas:
- name: AiStatus
  property_count: 4
  slug: jamframe-com-ai-status
- name: DesignGenerateRequest
  property_count: 11
  slug: jamframe-com-design-generate-request
- name: RenderItem
  property_count: 13
  slug: jamframe-com-render-item
- name: RenderJob
  property_count: 11
  slug: jamframe-com-render-job
- name: RenderRequest
  property_count: 9
  slug: jamframe-com-render-request
- name: SocialPostInput
  property_count: 12
  slug: jamframe-com-social-post-input
jsonld:
- class_count: 70
  name: Jamframe Com Context
  property_count: 232
  slug: jamframe-com-context
layout: provider
modified: '2026-11-21'
name: JamFrame
nav: Providers
network: true
overview: 'JamFrame publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including AI API, Auth API, Designs API, and 8 more. Tagged areas include Artificial Intelligence, Automation, Design, and Social Media.


  The JamFrame catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  JamFrame''s developer surface includes support, authentication, getting-started guide, documentation, pricing, engineering blog, and 20 more developer resources.'
plans:
- name: JamFrame Plans Pricing
  plan_count: 4
  slug: jamframe-com-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 2
  name: JamFrame Rate Limits
  slug: jamframe-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: JamFrame API Rules
  rule_count: 62
  severity_counts:
    error: 48
    hint: 0
    info: 4
    warn: 10
  slug: jamframe-com-rules
score:
  band: developing
  composite: 48.9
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
    base: 49.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.94
  coverage:
    artifact_dirs: 27
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 74.8
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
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
screenshot: https://apis.io/screenshots/jamframe-com/jamframe-com-2026-12-08T221552.png
security:
- kind: authentication
  name: JamFrame Authentication
  slug: jamframe-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: JamFrame Domain Security
  slug: jamframe-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jamframe-com
tags:
- Artificial Intelligence
- Automation
- Design
- Social Media
website: https://jamframe.com
---
