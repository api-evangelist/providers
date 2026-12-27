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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 106
  human_in_the_loop: 2
  name: Masko AI Agentic Access
  operation_count: 176
  slug: masko-ai-agentic-access
  summary_line: 176 operations · 106 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.masko.ai
  baseurl_source: declared
  description: The Analyze API from Masko AI — 1 operation(s) for analyze.
  name: Masko AI Analyze API
  slug: masko-ai-analyze-api
- baseURL: https://api.masko.ai
  baseurl_source: declared
  description: 'An asset is a single file: one PNG, one MP4, one WebM. Assets belong to an item (their pose) and a collection (their mascot). Use these endpoints when you need raw file metadata, signed URLs, or want '
  name: Masko AI Assets API
  slug: masko-ai-assets-api
- baseURL: https://api.masko.ai
  baseurl_source: declared
  description: The Authentication API from Masko AI — 5 operation(s) for authentication.
  name: Masko AI Authentication API
  slug: masko-ai-authentication-api
- baseURL: https://api.masko.ai
  baseurl_source: declared
  description: The Canvases API from Masko AI — 30 operation(s) for canvases.
  name: Masko AI Canvases API
  slug: masko-ai-canvases-api
- baseURL: https://api.masko.ai
  baseurl_source: declared
  description: The Collections API from Masko AI — 9 operation(s) for collections.
  name: Masko AI Collections API
  slug: masko-ai-collections-api
- baseURL: https://api.masko.ai
  baseurl_source: declared
  description: The Credits API from Masko AI — 5 operation(s) for credits.
  name: Masko AI Credits API
  slug: masko-ai-credits-api
- baseURL: https://api.masko.ai
  baseurl_source: declared
  description: The Feedback API from Masko AI — 1 operation(s) for feedback.
  name: Masko AI Feedback API
  slug: masko-ai-feedback-api
- baseURL: https://api.masko.ai
  baseurl_source: declared
  description: The Generate API from Masko AI — 14 operation(s) for generate.
  name: Masko AI Generate API
  slug: masko-ai-generate-api
- baseURL: https://api.masko.ai
  baseurl_source: declared
  description: 'An item is a single pose or state of your mascot (e.g. "waving", "sitting"). Each item groups the assets generated for that pose: the image, its transparent variant, and any animations derived from it'
  name: Masko AI Items API
  slug: masko-ai-items-api
- baseURL: https://api.masko.ai
  baseurl_source: declared
  description: The Jobs API from Masko AI — 2 operation(s) for jobs.
  name: Masko AI Jobs API
  slug: masko-ai-jobs-api
- baseURL: https://api.masko.ai
  baseurl_source: declared
  description: The Mascots API from Masko AI — 14 operation(s) for mascots.
  name: Masko AI Mascots API
  slug: masko-ai-mascots-api
- baseURL: https://api.masko.ai
  baseurl_source: declared
  description: The Projects API from Masko AI — 2 operation(s) for projects.
  name: Masko AI Projects API
  slug: masko-ai-projects-api
- baseURL: https://api.masko.ai
  baseurl_source: declared
  description: The References API from Masko AI — 4 operation(s) for references.
  name: Masko AI References API
  slug: masko-ai-references-api
- baseURL: https://api.masko.ai
  baseurl_source: declared
  description: The Settings API from Masko AI — 4 operation(s) for settings.
  name: Masko AI Settings API
  slug: masko-ai-settings-api
- baseURL: https://api.masko.ai
  baseurl_source: declared
  description: 'A mascot''s own sounds: a giggle, a squeal, a word or two, uploaded from any audio file. Masko measures and listens to each. An animation with sound: true on POST /v1/collections/{id}/generate uses one'
  name: Masko AI Sounds API
  slug: masko-ai-sounds-api
- baseURL: https://api.masko.ai
  baseurl_source: declared
  description: The Styles API from Masko AI — 2 operation(s) for styles.
  name: Masko AI Styles API
  slug: masko-ai-styles-api
- baseURL: https://api.masko.ai
  baseurl_source: declared
  description: The Suggestions API from Masko AI — 2 operation(s) for suggestions.
  name: Masko AI Suggestions API
  slug: masko-ai-suggestions-api
- baseURL: https://api.masko.ai
  baseurl_source: declared
  description: The Upload API from Masko AI — 1 operation(s) for upload.
  name: Masko AI Upload API
  slug: masko-ai-upload-api
- baseURL: https://api.masko.ai
  baseurl_source: declared
  description: 'The voice a mascot speaks with in talking animations. Describe it, hear three samples for 1 credit, and keep one. A variant speaks with the Original''s voice until it gets its own. Then pass speech to '
  name: Masko AI Voice API
  slug: masko-ai-voice-api
- baseURL: https://api.masko.ai
  baseurl_source: declared
  description: The Webhooks API from Masko AI — 2 operation(s) for webhooks.
  name: Masko AI Webhooks API
  slug: masko-ai-webhooks-api
artifact_total: 37
asyncapis:
- description: ''
  name: Masko Ai Webhooks
  slug: masko-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/masko-ai/capabilities/masko-ai-capability-edges.yml
  title: Masko AI Business Capability Map
  type: CapabilityMap
  url: capabilities/masko-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/masko-ai/agentic-access/masko-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/masko-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/masko-ai/rules/masko-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/masko-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/masko-ai/json-ld/masko-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/masko-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/masko-ai/vocabulary/masko-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/masko-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/masko-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/masko-ai/asyncapi/masko-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/masko-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/masko-ai/data-model/masko-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/masko-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/masko-ai/changelog/masko-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/masko-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/masko-ai/conventions/masko-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/masko-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/masko-ai/conventions/masko-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/masko-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/masko-ai/authentication/masko-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/masko-ai-authentication.yml
- group: operate
  href: https://artifacts.apis.io/masko-ai/lifecycle/masko-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/masko-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/masko-ai/lifecycle/masko-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/masko-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/masko-ai/errors/masko-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/masko-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/masko-ai/conformance/masko-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/masko-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/masko-ai/llms/masko-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/masko-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/masko-ai/well-known/masko-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/masko-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/masko-ai/hosts/masko-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/masko-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/masko-ai/vendors/masko-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/masko-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/masko-ai/packages/masko-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/masko-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/masko-ai/packages/masko-ai-packages.yml
  title: ''
  type: Packages
  url: packages/masko-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://masko.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://masko.ai/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://masko.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://masko.ai/docs/tutorials/web-onboarding-mascot
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.masko.ai`
- group: docs
  title: ''
  type: APIReference
  url: https://masko.ai/docs/reference
- group: auth
  href: https://artifacts.apis.io/masko-ai/security/masko-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/masko-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://masko.ai/
created: '2026-11-18'
description: Masko AI provides an AI-powered mascot generator for apps, websites, and agents. Users can create a character from text or an image, generate consistent poses and transparent animations, and keep branding rules such as colors, props, and rules consistent across all outputs. The service offers a studio for interactive creation and an API for programmatic integration, enabling developers to embed dynamic mascots into their products.
image: https://assets.masko.ai/marketing/og/home-og-a681f67f.png
json_schemas:
- name: CreateAnimationBody
  property_count: 11
  slug: masko-ai-create-animation-body
- name: CreateCollectionBody
  property_count: 10
  slug: masko-ai-create-collection-body
- name: GenerateAllBody
  property_count: 12
  slug: masko-ai-generate-all-body
- name: MascotReleaseDelivery
  property_count: 9
  slug: masko-ai-mascot-release-delivery
- name: StudioCreateMascotBody
  property_count: 10
  slug: masko-ai-studio-create-mascot-body
- name: UpdateSettingsBody
  property_count: 2
  slug: masko-ai-update-settings-body
jsonld:
- class_count: 120
  name: Masko Ai Context
  property_count: 262
  slug: masko-ai-context
layout: provider
modified: '2026-11-18'
name: Masko AI
nav: Providers
network: true
overview: 'Masko AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Analyze API, Assets API, Authentication API, and 17 more. Tagged areas include Animated Characters, Mobile App SDK, Web App Integration, REST API, and Cross‑Platform Player.


  The Masko AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Masko AI''s developer surface includes changelog, authentication, documentation, getting-started guide, API reference, and 25 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Masko AI API Rules
  rule_count: 61
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 14
  slug: masko-ai-rules
score:
  band: developing
  composite: 44.7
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
    base: 44.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.67
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 68.7
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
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
screenshot: https://apis.io/screenshots/masko-ai/masko-ai-2026-12-08T230301.png
security:
- kind: authentication
  name: Masko AI Authentication
  slug: masko-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Masko AI Domain Security
  slug: masko-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: masko-ai-create-and-publish-collection
  slug: masko-ai-create-and-publish-collection
  url: https://artifacts.apis.io/masko-ai/skills/masko-ai-create-and-publish-collection.md
- name: masko-ai-create-project-with-export-settings
  slug: masko-ai-create-project-with-export-settings
  url: https://artifacts.apis.io/masko-ai/skills/masko-ai-create-project-with-export-settings.md
- name: masko-ai-export-asset
  slug: masko-ai-export-asset
  url: https://artifacts.apis.io/masko-ai/skills/masko-ai-export-asset.md
- name: masko-ai-generate-collection
  slug: masko-ai-generate-collection
  url: https://artifacts.apis.io/masko-ai/skills/masko-ai-generate-collection.md
- name: masko-ai-webhook-management
  slug: masko-ai-webhook-management
  url: https://artifacts.apis.io/masko-ai/skills/masko-ai-webhook-management.md
slug: masko-ai
tags:
- Animated Characters
- Mobile App SDK
- Web App Integration
- REST API
- Cross‑Platform Player
- Sticker Export
website: https://masko.ai/
---
