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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.3
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: songbrain-ai Agentic Access
  operation_count: 15
  slug: songbrain-ai-agentic-access
  summary_line: 15 operations · 4 acting
api_count: 1
apis:
- description: Music analysis API for AI video generation
  name: Songbrain API
  slug: songbrain-api
- baseURL: https://api.songbrain.ai/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The About API from songbrain-ai, for about.
  name: songbrain-ai About API
  slug: songbrain-ai-about-api
- baseURL: https://api.songbrain.ai/v1
  baseurl_source: declared
  description: The Account API from songbrain-ai, for account.
  name: songbrain-ai Account API
  slug: songbrain-ai-account-api
- baseURL: https://api.songbrain.ai/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Examples (no key) API from songbrain-ai, for examples (no key).
  name: songbrain-ai Examples (no key) API
  slug: songbrain-ai-examples-no-key-api
- baseURL: https://api.songbrain.ai/v1
  baseurl_source: declared
  description: The Songs API from songbrain-ai, for songs.
  name: songbrain-ai Songs API
  slug: songbrain-ai-songs-api
- baseURL: https://api.songbrain.ai/v1
  baseurl_source: declared
  description: The Webhooks API from songbrain-ai, for webhooks.
  name: songbrain-ai Webhooks API
  slug: songbrain-ai-webhooks-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/songbrain-ai/capabilities/songbrain-ai-capability-edges.yml
  title: songbrain-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/songbrain-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/songbrain-ai/plans/songbrain-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/songbrain-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/songbrain-ai/rules/songbrain-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/songbrain-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/songbrain-ai/json-ld/songbrain-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/songbrain-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/songbrain-ai/vocabulary/songbrain-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/songbrain-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/songbrain-ai/data-model/songbrain-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/songbrain-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/songbrain-ai/conventions/songbrain-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/songbrain-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/songbrain-ai/conventions/songbrain-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/songbrain-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.songbrain.ai/security
- group: design
  href: https://artifacts.apis.io/songbrain-ai/errors/songbrain-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/songbrain-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/songbrain-ai/conformance/songbrain-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/songbrain-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/songbrain-ai/llms/songbrain-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/songbrain-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/songbrain-ai/mcp/songbrain-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/songbrain-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/songbrain-ai/mcp/songbrain-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/songbrain-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/songbrain-ai/hosts/songbrain-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/songbrain-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/songbrain-ai/vendors/songbrain-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/songbrain-ai-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.songbrain.ai/status
- group: auth
  title: ''
  type: Security
  url: https://www.songbrain.ai/security
- group: start
  title: ''
  type: Login
  url: https://app.songbrain.ai/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.songbrain.ai/docs/api/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.songbrain.ai\
- group: auth
  href: https://artifacts.apis.io/songbrain-ai/security/songbrain-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/songbrain-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/songbrain-ai/security/songbrain-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/songbrain-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/songbrain-ai/security/songbrain-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/songbrain-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://songbrain.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.songbrain.ai/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://api.songbrain.ai/v1/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://www.songbrain.ai/api-access
- group: commercial
  title: ''
  type: Pricing
  url: https://www.songbrain.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.songbrain.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://www.songbrain.ai/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.songbrain.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.songbrain.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/songbrain-ai/terms/songbrain-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/songbrain-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/songbrain-ai/privacy/songbrain-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/songbrain-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/songbrain-ai/eligibility/songbrain-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/songbrain-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/songbrain-ai/ai-preferences/songbrain-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/songbrain-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/songbrain-ai/data-license/songbrain-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/songbrain-ai-data-license.yml
created: '2026-10-30'
description: Songbrain AI provides an AI-powered music video generation platform that analyzes songs to identify their strongest moments, beats, and mood, then creates beat‑synced video shot plans for creators. Users can generate up to five free song analyses per month, with paid options for higher volume and additional video direction features. The service offers a public API for developers to integrate music analysis into their own video tools, complete with example endpoints, documentation, and a Postman collection. Songbrain AI aims to simplify the creation of engaging music videos by leveraging AI to decode song DNA and automate visual storytelling.
image: https://www.songbrain.ai/og-image.png
jsonld:
- class_count: 3
  name: Songbrain Ai Context
  property_count: 7
  slug: songbrain-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.songbrain.ai.
  name: songbrain-ai MCP Server
  slug: songbrain-ai-mcp-yml
modified: '2026-10-30'
name: songbrain-ai
nav: Providers
network: true
overview: 'songbrain-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including About API, Account API, Examples (no key) API, and 3 more. Tagged areas include Company, Artificial Intelligence, Music, and Video.


  The songbrain-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  songbrain-ai''s developer surface includes changelog, documentation, API reference, getting-started guide, pricing, engineering blog, support, and 31 more developer resources.'
plans:
- name: songbrain-ai Plans Pricing
  plan_count: 3
  slug: songbrain-ai-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 1
  name: songbrain-ai Rate Limits
  slug: songbrain-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: songbrain-ai API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: songbrain-ai-rules
score:
  band: strong
  composite: 58.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.48
  coverage:
    artifact_dirs: 35
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.6
  facets:
    access_clarity: 89.4
    contract_governance: 22.0
    contract_quality: 59.6
    developer_ergonomics: 39.5
    discoverability: 66.7
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.9
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/songbrain-ai/songbrain-ai-2026-11-03T143519.png
security:
- kind: authentication
  name: songbrain-ai Authentication
  slug: songbrain-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: songbrain-ai Domain Security
  slug: songbrain-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: songbrain-ai Vulnerability Disclosure
  slug: songbrain-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: songbrain-ai Trust Center
  slug: songbrain-ai-trust-center
  summary_line: GDPR
skill_count: 2
skills:
- name: analyze-song
  slug: songbrain-ai-analyze-song
- name: get-example-shot-plan
  slug: songbrain-ai-get-example-shot-plan
slug: songbrain-ai
tags:
- Company
- Artificial Intelligence
- Music
- Video
website: https://songbrain.ai/
---
