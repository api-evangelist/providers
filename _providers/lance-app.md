---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    idempotency: false
    markdown_negotiation: na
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Lance Agentic Access
  operation_count: 16
  slug: lance-app-agentic-access
  summary_line: 16 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.lance.app
  baseurl_source: declared
  description: Powers appicon.co's free AI icon generator. Every caller gets 1 free generation per 24h per IP (no email or sign-in needed); beyond that, a `lance_sk_` bearer key unlocks paid generation at 10 credits
  name: Lance Lance.appicon API
  slug: lance-app-lance-appicon-api
- baseURL: https://api.lance.app
  baseurl_source: declared
  description: List teams, bundles, submission readiness, and mint short-lived ASC API tokens.
  name: Lance Lance.appstore API
  slug: lance-app-lance-appstore-api
- baseURL: https://api.lance.app
  baseurl_source: declared
  description: Transfer channel for files between agents and operators; objects auto-delete in ~9 hours.
  name: Lance Lance.artifacts API
  slug: lance-app-lance-artifacts-api
- baseURL: https://api.lance.app
  baseurl_source: declared
  description: Returns 202 immediately; poll GET chat_history for the reply.
  name: Lance Lance.chat API
  slug: lance-app-lance-chat-api
- baseURL: https://api.lance.app
  baseurl_source: declared
  description: Returns ok when the service is up.
  name: Lance Lance.health API
  slug: lance-app-lance-health-api
- baseURL: https://api.lance.app
  baseurl_source: declared
  description: Paginated newest-first message history with optional bundle/thread filters.
  name: Lance Lance.history API
  slug: lance-app-lance-history-api
- baseURL: https://api.lance.app
  baseurl_source: declared
  description: 'Without filters: org-wide active conversations. With bundle_id and/or thread_id: one conversation''s live status.'
  name: Lance Lance.status API
  slug: lance-app-lance-status-api
- baseURL: https://api.lance.app
  baseurl_source: declared
  description: 'Public endpoint: the unguessable id IS the secret. Returns the token as text/plain until expiry.'
  name: Lance Lance.token API
  slug: lance-app-lance-token-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/lance-app/agentic-access/lance-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lance-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/lance-app/plans/lance-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lance-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lance-app/rules/lance-app-rules.yml
  title: ''
  type: Spectral
  url: rules/lance-app-rules.yml
- group: design
  href: https://artifacts.apis.io/lance-app/json-ld/lance-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lance-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/lance-app/vocabulary/lance-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lance-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lance-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lance-app/data-model/lance-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lance-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/lance-app/errors/lance-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lance-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lance-app/conformance/lance-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lance-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lance-app/llms/lance-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lance-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/lance-app/well-known/lance-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lance-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/lance-app/hosts/lance-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lance-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/lance-app/vendors/lance-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lance-app-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lance.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lance.app/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://www.lance.app/docs
- group: auth
  href: https://artifacts.apis.io/lance-app/authentication/lance-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lance-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lance-app/security/lance-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lance-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lance.app/
created: '2026-11-14'
description: Lance provides an App Store Connect manager that lets developers upload, manage, and maintain iOS apps on the App Store without needing a Mac or Xcode. It builds, signs, and uploads apps from any codebase, integrates with Claude Code, Cursor, Codex, and handles certificates, provisioning, metadata, rejections, and in‑app purchase setup.
image: https://www.lance.app/og-image.png
json_schemas:
- name: int
  property_count: 0
  slug: lance-app-int
jsonld:
- class_count: 4
  name: Lance App Context
  property_count: 4
  slug: lance-app-context
layout: provider
modified: '2026-11-14'
name: Lance
nav: Providers
network: true
overview: 'Lance publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Lance.appicon API, Lance.appstore API, Lance.artifacts API, and 5 more. Tagged areas include Artificial Intelligence, App Store, Automation, iOS, and MCP.


  The Lance catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lance''s developer surface includes pricing, documentation, authentication, and 16 more developer resources.'
plans:
- name: Lance Plans Pricing
  plan_count: 2
  slug: lance-app-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Lance API Rules
  rule_count: 41
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 2
  slug: lance-app-rules
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 15.1
      score: 14.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.98
  coverage:
    artifact_dirs: 23
    catalog_earned: 61.2
    catalog_earned_first_party: 8.0
    catalog_gap: 53.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 54.2
    developer_ergonomics: 22.7
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 34.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lance-app/lance-app-2026-12-08T223859.png
security:
- kind: authentication
  name: Lance Authentication
  slug: lance-app-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Lance Domain Security
  slug: lance-app-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: lance-app-create-appicon-job
  slug: lance-app-create-appicon-job
  url: https://artifacts.apis.io/lance-app/skills/lance-app-create-appicon-job.md
slug: lance-app
tags:
- Artificial Intelligence
- App Store
- Automation
- iOS
- MCP
website: https://lance.app/
---
