---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 0
  name: MakeAIVideo Agentic Access
  operation_count: 65
  slug: makeaivideo-ai-agentic-access
  summary_line: 65 operations · 38 acting
api_count: 1
apis:
- baseURL: https://app.makeaivideo.ai/api/v1
  baseurl_source: declared
  description: CLI device-code login (RFC 8628). Unauthenticated.
  name: MakeAIVideo Auth API
  slug: makeaivideo-ai-auth-api
- baseURL: https://app.makeaivideo.ai/api/v1
  baseurl_source: declared
  description: The Brand kit API from MakeAIVideo — 2 operation(s) for brand kit.
  name: MakeAIVideo Brand kit API
  slug: makeaivideo-ai-brand-kit-api
- baseURL: https://app.makeaivideo.ai/api/v1
  baseurl_source: declared
  description: The Characters API from MakeAIVideo — 4 operation(s) for characters.
  name: MakeAIVideo Characters API
  slug: makeaivideo-ai-characters-api
- baseURL: https://app.makeaivideo.ai/api/v1
  baseurl_source: declared
  description: The Ideas API from MakeAIVideo — 2 operation(s) for ideas.
  name: MakeAIVideo Ideas API
  slug: makeaivideo-ai-ideas-api
- baseURL: https://app.makeaivideo.ai/api/v1
  baseurl_source: declared
  description: The Introspection API from MakeAIVideo — 3 operation(s) for introspection.
  name: MakeAIVideo Introspection API
  slug: makeaivideo-ai-introspection-api
- baseURL: https://app.makeaivideo.ai/api/v1
  baseurl_source: declared
  description: The Music API from MakeAIVideo — 1 operation(s) for music.
  name: MakeAIVideo Music API
  slug: makeaivideo-ai-music-api
- baseURL: https://app.makeaivideo.ai/api/v1
  baseurl_source: declared
  description: Connect social accounts and post finished videos to them.
  name: MakeAIVideo Publishing API
  slug: makeaivideo-ai-publishing-api
- baseURL: https://app.makeaivideo.ai/api/v1
  baseurl_source: declared
  description: Write or structure a script before rendering.
  name: MakeAIVideo Scripts API
  slug: makeaivideo-ai-scripts-api
- baseURL: https://app.makeaivideo.ai/api/v1
  baseurl_source: declared
  description: The Uploads API from MakeAIVideo — 4 operation(s) for uploads.
  name: MakeAIVideo Uploads API
  slug: makeaivideo-ai-uploads-api
- baseURL: https://app.makeaivideo.ai/api/v1
  baseurl_source: declared
  description: Create, inspect, edit, regenerate, export and download videos.
  name: MakeAIVideo Videos API
  slug: makeaivideo-ai-videos-api
- baseURL: https://app.makeaivideo.ai/api/v1
  baseurl_source: declared
  description: The Voices API from MakeAIVideo — 3 operation(s) for voices.
  name: MakeAIVideo Voices API
  slug: makeaivideo-ai-voices-api
- baseURL: https://app.makeaivideo.ai/api/v1
  baseurl_source: declared
  description: The Webhooks API from MakeAIVideo — 4 operation(s) for webhooks.
  name: MakeAIVideo Webhooks API
  slug: makeaivideo-ai-webhooks-api
- baseURL: https://app.makeaivideo.ai/api/v1
  baseurl_source: declared
  description: The Workspace API from MakeAIVideo — 1 operation(s) for workspace.
  name: MakeAIVideo Workspace API
  slug: makeaivideo-ai-workspace-api
artifact_total: 31
asyncapis:
- description: ''
  name: Makeaivideo Ai Webhooks
  slug: makeaivideo-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/makeaivideo-ai/capabilities/makeaivideo-ai-capability-edges.yml
  title: MakeAIVideo Business Capability Map
  type: CapabilityMap
  url: capabilities/makeaivideo-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/makeaivideo-ai/agentic-access/makeaivideo-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/makeaivideo-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/makeaivideo-ai/plans/makeaivideo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/makeaivideo-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/makeaivideo-ai/rules/makeaivideo-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/makeaivideo-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/makeaivideo-ai/json-ld/makeaivideo-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/makeaivideo-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/makeaivideo-ai/vocabulary/makeaivideo-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/makeaivideo-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/makeaivideo-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/makeaivideo-ai/asyncapi/makeaivideo-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/makeaivideo-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/makeaivideo-ai/data-model/makeaivideo-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/makeaivideo-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/makeaivideo-ai/cli/makeaivideo-ai-cli.yml
  title: ''
  type: CLI
  url: cli/makeaivideo-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/makeaivideo-ai/conventions/makeaivideo-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/makeaivideo-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/makeaivideo-ai/conventions/makeaivideo-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/makeaivideo-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/makeaivideo-ai/authentication/makeaivideo-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/makeaivideo-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/makeaivideo-ai/errors/makeaivideo-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/makeaivideo-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/makeaivideo-ai/conformance/makeaivideo-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/makeaivideo-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/makeaivideo-ai/llms/makeaivideo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/makeaivideo-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/makeaivideo-ai/well-known/makeaivideo-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/makeaivideo-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/makeaivideo-ai/hosts/makeaivideo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/makeaivideo-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/makeaivideo-ai/vendors/makeaivideo-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/makeaivideo-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/makeaivideo-ai/packages/makeaivideo-ai-packages.yml
  title: ''
  type: Packages
  url: packages/makeaivideo-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://makeaivideo.ai/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://makeaivideo.ai/help
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@makeaivideo/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://makeaivideo.ai/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://makeaivideo.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.makeaivideo.ai/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/makeaivideo-ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://makeaivideo.ai/developers
- group: company
  title: ''
  type: Blog
  url: https://makeaivideo.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://makeaivideo.ai/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://makeaivideo.ai/docs
- group: auth
  href: https://artifacts.apis.io/makeaivideo-ai/security/makeaivideo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/makeaivideo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://makeaivideo.ai/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/makeaivideo-ai/cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/makeaivideo-ai/mcp
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://makeaivideo.ai/.well-known/agent-skills/index.json
created: '2026-11-17'
description: MakeAIVideo provides an AI video generation platform that creates videos from prompts, scripts, images, or avatars. It offers tools for ads, explainer videos, product demos, and social media clips, and allows users to post generated videos to TikTok, Instagram, YouTube and other platforms. The service is available via a web interface, CLI, and API for developers and creators.
image: https://makeaivideo.ai/brand/og-image.jpg
json_schemas:
- name: CreateVideo
  property_count: 17
  slug: makeaivideo-ai-create-video
- name: Me
  property_count: 5
  slug: makeaivideo-ai-me
- name: Post
  property_count: 14
  slug: makeaivideo-ai-post
- name: SocialAccounts
  property_count: 4
  slug: makeaivideo-ai-social-accounts
- name: Tools
  property_count: 1
  slug: makeaivideo-ai-tools
- name: Video
  property_count: 12
  slug: makeaivideo-ai-video
jsonld:
- class_count: 16
  name: Makeaivideo Ai Context
  property_count: 87
  slug: makeaivideo-ai-context
layout: provider
modified: '2026-11-17'
name: MakeAIVideo
nav: Providers
network: true
overview: 'MakeAIVideo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Auth API, Brand kit API, Characters API, and 10 more. Tagged areas include AI Video Generation, Social Media Content, Advertising, and Developer API.


  The MakeAIVideo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  MakeAIVideo''s developer surface includes CLI, authentication, support, pricing, engineering blog, getting-started guide, API reference, and 29 more developer resources.'
plans:
- name: MakeAIVideo Plans Pricing
  plan_count: 4
  slug: makeaivideo-ai-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: MakeAIVideo API Rules
  rule_count: 53
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 5
  slug: makeaivideo-ai-rules
score:
  band: developing
  composite: 54.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.26
  coverage:
    artifact_dirs: 29
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 68.0
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 54.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/makeaivideo-ai/makeaivideo-ai-2026-12-08T225834.png
security:
- kind: authentication
  name: MakeAIVideo Authentication
  slug: makeaivideo-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: MakeAIVideo Domain Security
  slug: makeaivideo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: makeaivideo-ai-create-and-generate-video
  slug: makeaivideo-ai-create-and-generate-video
  url: https://artifacts.apis.io/makeaivideo-ai/skills/makeaivideo-ai-create-and-generate-video.md
- name: makeaivideo-ai-create-and-test-webhook
  slug: makeaivideo-ai-create-and-test-webhook
  url: https://artifacts.apis.io/makeaivideo-ai/skills/makeaivideo-ai-create-and-test-webhook.md
- name: makeaivideo-ai-create-script-from-article
  slug: makeaivideo-ai-create-script-from-article
  url: https://artifacts.apis.io/makeaivideo-ai/skills/makeaivideo-ai-create-script-from-article.md
- name: makeaivideo-ai-publish-video
  slug: makeaivideo-ai-publish-video
  url: https://artifacts.apis.io/makeaivideo-ai/skills/makeaivideo-ai-publish-video.md
- name: makeaivideo-ai-upload-media
  slug: makeaivideo-ai-upload-media
  url: https://artifacts.apis.io/makeaivideo-ai/skills/makeaivideo-ai-upload-media.md
slug: makeaivideo-ai
tags:
- AI Video Generation
- Social Media Content
- Advertising
- Developer API
website: https://makeaivideo.ai/
---
