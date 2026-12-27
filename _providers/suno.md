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
    error_semantics: false
    event_surface_described: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Suno, Inc. Agentic Access
  operation_count: 3
  slug: suno-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- baseURL: https://docs.sunoapi.org/
  baseurl_source: declared
  description: Lyrics generation endpoints
  name: Suno Lyrics API
  slug: suno-lyrics-api
- baseURL: https://docs.sunoapi.org/
  baseurl_source: declared
  description: Music generation endpoints
  name: Suno Music API
  slug: suno-music-api
artifact_total: 19
asyncapis:
- description: ''
  name: Suno Webhooks
  slug: suno-webhooks
collections:
- collection_type: open
  name: Suno API (sunoapi.org) Lyrics API
  slug: open-suno-lyrics-api
- collection_type: open
  name: Suno API (sunoapi.org) Lyrics Music API
  slug: open-suno-music-api
- collection_type: open
  name: Suno API (sunoapi.org)
  slug: open-suno
common:
- group: design
  href: https://artifacts.apis.io/suno/rules/suno-rules.yml
  title: ''
  type: Spectral
  url: rules/suno-rules.yml
- group: design
  href: https://artifacts.apis.io/suno/json-ld/suno-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/suno-context.jsonld
- group: design
  href: https://artifacts.apis.io/suno/vocabulary/suno-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/suno-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/suno/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/suno/asyncapi/suno-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/suno-webhooks.yml
- group: design
  href: https://artifacts.apis.io/suno/data-model/suno-data-model.yml
  title: ''
  type: DataModel
  url: data-model/suno-data-model.yml
- group: operate
  href: https://artifacts.apis.io/suno/changelog/suno-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/suno-changelog.yml
- group: design
  href: https://artifacts.apis.io/suno/conformance/suno-conformance.yml
  title: ''
  type: Conformance
  url: conformance/suno-conformance.yml
- group: agent
  href: https://artifacts.apis.io/suno/llms/suno-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/suno-llms.txt
- group: agent
  href: https://artifacts.apis.io/suno/well-known/suno-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/suno-well-known.yml
- group: other
  href: https://artifacts.apis.io/suno/hosts/suno-hosts.yml
  title: ''
  type: Hosts
  url: hosts/suno-hosts.yml
- group: build
  href: https://artifacts.apis.io/suno/integrations/suno-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/suno-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/suno/vendors/suno-vendors.yml
  title: ''
  type: Vendors
  url: vendors/suno-vendors.yml
- group: build
  href: https://artifacts.apis.io/suno/packages/suno-packages.yml
  title: ''
  type: SDKs
  url: packages/suno-packages.yml
- group: build
  href: https://artifacts.apis.io/suno/packages/suno-packages.yml
  title: ''
  type: Packages
  url: packages/suno-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://suno.com/release-notes
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sunoapi.org/suno-api/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://help.suno.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sunoapi.org/2517857m0
- group: agent
  href: https://artifacts.apis.io/suno/agentic-access/suno-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/suno-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/suno/security/suno-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/suno-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/suno/authentication/suno-authentication.yml
  title: ''
  type: Authentication
  url: authentication/suno-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/suno-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/suno-ai
- group: company
  title: ''
  type: Website
  url: https://suno.com/
- group: commercial
  href: https://artifacts.apis.io/suno/plans/suno-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/suno-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/suno/rate-limits/suno-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/suno-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/suno/finops/suno-finops.yml
  title: ''
  type: FinOps
  url: finops/suno-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.sunoapi.org/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://blog.suno.com/
- group: company
  title: ''
  type: AlternateWebsite
  url: https://www.suno.ai
- group: company
  title: ''
  type: About
  url: https://suno.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://suno.com/pricing
- group: other
  title: ''
  type: Studio
  url: https://suno.com/studio
- group: operate
  title: ''
  type: Help
  url: https://help.suno.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://suno.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://suno.com/privacy
- group: build
  title: ''
  type: GitHub
  url: https://github.com/suno-ai
- group: other
  title: ''
  type: Bark
  url: https://github.com/suno-ai/bark
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/SunoMusic
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/suno-ai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@SunoMusic
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/sunomusic
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@sunomusic
- group: company
  title: ''
  type: Careers
  url: https://suno.com/careers
- group: commercial
  href: https://artifacts.apis.io/suno/terms/suno-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/suno-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/suno/privacy/suno-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/suno-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/suno/eligibility/suno-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/suno-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/suno/ai-preferences/suno-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/suno-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/suno/data-license/suno-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/suno-data-license.yml
coverage:
  checked: '2026-12-11'
  detail: Docs at https://docs.sunoapi.org return HTML without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.sunoapi.org
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-08'
description: Suno is an AI music generation platform that enables anyone to create full songs, including vocals and instrumentation, from natural language prompts. The company positions itself as a creative entertainment platform, offering tools like Suno Studio for browser‑based music creation, a library of models built in partnership with artists, and a range of subscription plans that provide credits for commercial use, while Suno does not publish an official developer API, third‑party services sometimes wrap reverse‑engineered access, which the company does not endorse. Suno’s mission to make music creation participatory and accessible to all, supporting creators from beginners to professionals.
finops:
- has_sources: true
  method: generated
  name: Suno, Inc. Finops
  primary_unit: ''
  service_category: AI
  slug: suno-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/suno.png
json_schemas:
- name: GenerateLyricsRequest
  property_count: 2
  slug: suno-generate-lyrics-request
- name: GenerateMusicRequest
  property_count: 14
  slug: suno-generate-music-request
- name: MusicRecordInfoResponse
  property_count: 3
  slug: suno-music-record-info-response
- name: TaskResponse
  property_count: 3
  slug: suno-task-response
jsonld:
- class_count: 5
  name: Suno Context
  property_count: 25
  slug: suno-context
layout: provider
modified: '2026-08-08'
name: Suno, Inc.
nav: Providers
network: true
overview: 'Suno, Inc. publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Suno Lyrics API and Suno Music API. Tagged areas include Artificial Intelligence, Music Generation, Audio, Generative, and Text-to-Speech.


  The Suno, Inc. catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Suno, Inc.''s developer surface includes changelog, getting-started guide, documentation, authentication, engineering blog, pricing, GitHub presence, and 43 more developer resources.'
plans:
- name: Suno, Inc. Plans Pricing
  plan_count: 2
  slug: suno-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 1
  name: Suno, Inc. Rate Limits
  slug: suno-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Suno, Inc. API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: suno-rules
score:
  band: developing
  composite: 52.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.17
      facet: regulatory
      mean: 17.9
      score: 19.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.26
  coverage:
    artifact_dirs: 36
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 73.4
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 31.0
  previous_composite: 52.2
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/suno/suno-2026-06-20T194658.png
security:
- kind: authentication
  name: Suno, Inc. Authentication
  slug: suno-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Suno, Inc. Domain Security
  slug: suno-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: suno-music-generation
  slug: suno-music-generation
  url: https://artifacts.apis.io/suno/skills/suno-music-generation.md
slug: suno
tags:
- Artificial Intelligence
- Music Generation
- Audio
- Generative
- Text-to-Speech
- Music
website: https://suno.com/
---
