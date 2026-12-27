---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 1
  name: majr-app Agentic Access
  operation_count: 15
  slug: majr-app-agentic-access
  summary_line: 15 operations · 8 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://seo.majr.app
  baseurl_source: declared
  description: Fetch one URL (SSRF-guarded) and score its technical SEO + AI-readiness signals.
  name: majr-app Audit API
  phrasing_intents:
  - id: auditPage
    intent: Score a page's technical SEO and AI-readiness
    question: How ready is a page for AI search?
  phrasing_ops: 1
  slug: majr-app-audit-api
- baseURL: https://dispatch.majr.app
  baseurl_source: declared
  conformant_ops: 0
  description: Who this service is and where its contracts live.
  name: majr-app Discovery API
  phrasing_intents:
  - id: getServiceCard
    intent: Get the service card
    question: What is this service and where are its contracts?
  - id: getCatalog
    intent: List every MAJR Agent Service
    question: Can I get a machine-readable catalog of all MAJR Agent Services?
  phrasing_ops: 2
  slug: majr-app-discovery-api
- baseURL: https://dispatch.majr.app
  baseurl_source: declared
  description: 'The capability: dev log in, release-notes Markdown out.'
  name: majr-app Drafting API
  phrasing_intents:
  - id: draftDispatch
    intent: Draft customer release notes from a dev log
    question: How do I turn a list of commit subjects and PR titles into release notes?
  phrasing_ops: 1
  slug: majr-app-drafting-api
- baseURL: https://encoding.majr.app
  baseurl_source: declared
  description: The Encode API from majr-app — 1 operation(s) for encode.
  name: majr-app Encode API
  phrasing_intents:
  - id: enqueueEncode
    intent: Encode an upload into streaming media
    question: How do I turn a video into HLS or an audio file into AAC?
  phrasing_ops: 1
  slug: majr-app-encode-api
- baseURL: https://seo.majr.app
  baseurl_source: declared
  description: Pure artifact generation — JSON in, artifact out, no fetches, no state.
  name: majr-app Generation API
  phrasing_intents:
  - id: generateHead
    intent: Render a page's title, description and Open Graph block
    question: How do I generate the <title> and Open Graph tags for a page?
  - id: generateRobots
    intent: Render robots.txt with AI crawler rules
    question: How do I welcome AI crawlers in my robots.txt?
  - id: generateSitemap
    intent: Render a sitemap.xml
    question: How do I generate a sitemaps.org-valid sitemap.xml?
  - id: generateLlmsTxt
    intent: Render llms.txt for answer engines
    question: How do I make answer engines cite my site accurately?
  phrasing_ops: 4
  slug: majr-app-generation-api
- baseURL: https://encoding.majr.app
  baseurl_source: declared
  conformant_ops: 1
  description: The Healthz API from majr-app — 1 operation(s) for healthz.
  name: majr-app Healthz API
  phrasing_intents:
  - id: healthz
    intent: Check the service liveness
    question: Is the media encoding service up?
  phrasing_ops: 1
  slug: majr-app-healthz-api
- baseURL: https://encoding.majr.app
  baseurl_source: declared
  description: The Jobs API from majr-app — 1 operation(s) for jobs.
  name: majr-app Jobs API
  phrasing_intents:
  - id: getJob
    intent: Check an encoding job's status
    question: Has my video finished encoding yet?
  phrasing_ops: 1
  slug: majr-app-jobs-api
- baseURL: https://encoding.majr.app
  baseurl_source: declared
  description: The Uploads API from majr-app — 1 operation(s) for uploads.
  name: majr-app Uploads API
  phrasing_intents:
  - id: createUpload
    intent: Mint a presigned upload into managed storage
    question: How do I get a presigned upload URL for a file I don't want to store myself?
  phrasing_ops: 1
  slug: majr-app-uploads-api
- baseURL: https://dispatch.majr.app
  baseurl_source: declared
  description: Your metered usage (drafts + token counts).
  name: majr-app Usage API
  phrasing_intents:
  - id: getUsage
    intent: Get my month-to-date and lifetime usage
    question: How many usage drafts have I written this month?
  phrasing_ops: 1
  slug: majr-app-usage-api
- baseURL: https://dispatch.majr.app
  baseurl_source: declared
  description: Your account's brand-voice floor (composed beneath every draft).
  name: majr-app Voice API
  phrasing_intents:
  - id: getVoice
    intent: Read my account's brand-voice floor
    question: What text gets composed beneath every release notes draft?
  phrasing_ops: 1
  slug: majr-app-voice-api
artifact_total: 34
asyncapis:
- description: ''
  name: Majr App Webhooks
  slug: majr-app-webhooks
common:
- group: other
  href: https://artifacts.apis.io/majr-app/capabilities/majr-app-capability-edges.yml
  title: majr-app Business Capability Map
  type: CapabilityMap
  url: capabilities/majr-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/majr-app/mcp/majr-app-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/majr-app-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/majr-app/agentic-access/majr-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/majr-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/majr-app/rules/majr-app-rules.yml
  title: ''
  type: Spectral
  url: rules/majr-app-rules.yml
- group: design
  href: https://artifacts.apis.io/majr-app/json-ld/majr-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/majr-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/majr-app/vocabulary/majr-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/majr-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/majr-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/majr-app/asyncapi/majr-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/majr-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/majr-app/data-model/majr-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/majr-app-data-model.yml
- group: operate
  href: https://artifacts.apis.io/majr-app/changelog/majr-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/majr-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/majr-app/errors/majr-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/majr-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/majr-app/conformance/majr-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/majr-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/majr-app/llms/majr-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/majr-app-llms.txt
- group: other
  href: https://artifacts.apis.io/majr-app/hosts/majr-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/majr-app-hosts.yml
- group: auth
  href: https://artifacts.apis.io/majr-app/authentication/majr-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/majr-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/majr-app/security/majr-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/majr-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://majr.app/
- group: docs
  title: ''
  type: Documentation
  url: https://dispatch.majr.app/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dispatch.majr.app/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://majr.app/quickstart/seo
- group: operate
  title: ''
  type: ChangeLog
  url: https://majr.app/whats-new
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://majr.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://majr.app/terms
- group: start
  title: ''
  type: SignUp
  url: https://majr.app/keys/
- group: commercial
  href: https://artifacts.apis.io/majr-app/terms/majr-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/majr-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/majr-app/privacy/majr-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/majr-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/majr-app/eligibility/majr-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/majr-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/majr-app/ai-preferences/majr-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/majr-app-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/majr-app/data-license/majr-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/majr-app-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://dispatch.majr.app/openapi.json
  - status: null
    url: https://encoding.majr.app/openapi.json
  - status: null
    url: https://seo.majr.app/openapi.json
  - status: 401
    url: https://dispatch.majr.app/mcp
  - status: 401
    url: https://encoding.majr.app/mcp
  - status: 401
    url: https://seo.majr.app/mcp
  reason: partner-login
  state: gated
created: '2026-10-29'
description: MAJR provides agent services that expose shared, product‑neutral capabilities such as Dispatch (release‑note generation), AI SEO (search‑engine and AI answer‑engine optimization), and Media Encoding (video, audio, and image processing). These services are offered via a simple MCP‑based HTTP interface with a single bearer‑auth key, enabling developers to integrate powerful media and marketing functions without building them from scratch. The platform is hosted at majr.app and documented across sub‑domains for each service.
image: https://majr.app/og.jpg?v=1
json_schemas:
- name: AuditRequest
  property_count: 2
  slug: majr-app-audit-request
- name: AuditResponse
  property_count: 6
  slug: majr-app-audit-response
- name: DraftRequest
  property_count: 5
  slug: majr-app-draft-request
- name: DraftResponse
  property_count: 2
  slug: majr-app-draft-response
- name: EncodeRequest
  property_count: 8
  slug: majr-app-encode-request
- name: EncodeStatus
  property_count: 2
  slug: majr-app-encode-status
- name: HeadRequest
  property_count: 9
  slug: majr-app-head-request
- name: JobState
  property_count: 8
  slug: majr-app-job-state
- name: LlmsTxtRequest
  property_count: 6
  slug: majr-app-llms-txt-request
- name: RobotsRequest
  property_count: 5
  slug: majr-app-robots-request
- name: SitemapRequest
  property_count: 3
  slug: majr-app-sitemap-request
- name: UploadContract
  property_count: 4
  slug: majr-app-upload-contract
- name: UploadRequest
  property_count: 1
  slug: majr-app-upload-request
- name: UsageResponse
  property_count: 6
  slug: majr-app-usage-response
- name: VoiceResponse
  property_count: 3
  slug: majr-app-voice-response
jsonld:
- class_count: 33
  name: Majr App Context
  property_count: 82
  slug: majr-app-context
layout: provider
modified: '2026-10-29'
name: majr-app
nav: Providers
network: true
overview: 'majr-app publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Audit API, Discovery API, Drafting API, and 7 more. Tagged areas include Company, Artificial Intelligence, Media, SEO, and Encoding.


  The majr-app catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  majr-app''s developer surface includes changelog, authentication, documentation, getting-started guide, signup flow, and 24 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: majr-app API Rules
  rule_count: 12
  severity_counts:
    error: 9
    hint: 0
    info: 2
    warn: 1
  slug: majr-app-rules
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.2
  coverage:
    artifact_dirs: 34
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 66.4
    developer_ergonomics: 30.7
    discoverability: 80.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/majr-app/majr-app-2026-11-03T135257.png
security:
- kind: authentication
  name: majr-app Authentication
  slug: majr-app-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: majr-app Domain Security
  slug: majr-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: dispatch
  slug: majr-app-dispatch
  url: https://artifacts.apis.io/majr-app/skills/majr-app-dispatch.md
- name: encoding
  slug: majr-app-encoding
  url: https://artifacts.apis.io/majr-app/skills/majr-app-encoding.md
- name: seo
  slug: majr-app-seo
  url: https://artifacts.apis.io/majr-app/skills/majr-app-seo.md
slug: majr-app
tags:
- Company
- Artificial Intelligence
- Media
- SEO
- Encoding
- Agent Services
website: https://majr.app/
---
