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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: ScribeToAny Agentic Access
  operation_count: 8
  slug: scribetoany-com-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 1
apis:
- baseURL: https://scribetoany.com/api/v1
  baseurl_source: declared
  description: The Files API from ScribeToAny — 2 operation(s) for files.
  name: ScribeToAny Files API
  slug: scribetoany-com-files-api
- baseURL: https://scribetoany.com/api/v1
  baseurl_source: declared
  description: The Me API from ScribeToAny — 1 operation(s) for me.
  name: ScribeToAny Me API
  slug: scribetoany-com-me-api
- baseURL: https://scribetoany.com/api/v1
  baseurl_source: declared
  description: The Transcriptions API from ScribeToAny — 3 operation(s) for transcriptions.
  name: ScribeToAny Transcriptions API
  slug: scribetoany-com-transcriptions-api
- baseURL: https://scribetoany.com/api/v1
  baseurl_source: declared
  description: The Usage API from ScribeToAny — 1 operation(s) for usage.
  name: ScribeToAny Usage API
  slug: scribetoany-com-usage-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/scribetoany-com/capabilities/scribetoany-com-capability-edges.yml
  title: ScribeToAny Business Capability Map
  type: CapabilityMap
  url: capabilities/scribetoany-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/scribetoany-com/agentic-access/scribetoany-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scribetoany-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/scribetoany-com/plans/scribetoany-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scribetoany-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/scribetoany-com/rules/scribetoany-com-rules.yml
  title: ''
  type: Spectral
  url: rules/scribetoany-com-rules.yml
- group: design
  href: https://artifacts.apis.io/scribetoany-com/json-ld/scribetoany-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scribetoany-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/scribetoany-com/vocabulary/scribetoany-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scribetoany-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/scribetoany-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/scribetoany-com/data-model/scribetoany-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scribetoany-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/scribetoany-com/errors/scribetoany-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scribetoany-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scribetoany-com/conformance/scribetoany-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scribetoany-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scribetoany-com/llms/scribetoany-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scribetoany-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/scribetoany-com/well-known/scribetoany-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scribetoany-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/scribetoany-com/hosts/scribetoany-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scribetoany-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/scribetoany-com/vendors/scribetoany-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scribetoany-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scribetoany.com/terms
- group: operate
  title: ''
  type: Support
  url: https://scribetoany.com/help
- group: auth
  title: ''
  type: Security
  url: https://scribetoany.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scribetoany.com/privacy
- group: start
  title: ''
  type: Login
  url: https://scribetoany.com/auth/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://scribetoany.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://scribetoany.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://scribetoany.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://scribetoany.com/pricing
- group: auth
  href: https://artifacts.apis.io/scribetoany-com/scopes/scribetoany-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/scribetoany-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/scribetoany-com/authentication/scribetoany-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scribetoany-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/scribetoany-com/security/scribetoany-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scribetoany-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scribetoany.com/
created: '2026-11-23'
description: ScribeToAny provides AI-powered transcription and translation services, converting audio and video files into searchable text, subtitles, and multiple export formats. The platform supports over 98 languages for transcription and 134+ languages for translation, offering tools such as video‑to‑text, podcast transcription, subtitle generation, and integrations with ChatGPT, Claude, and Notion. It operates fully in the browser, ensuring user privacy by not training AI on uploaded files and offering a free tier with daily limits.
image: https://scribetoany.com/og/home/en.png
json_schemas:
- name: TranscribeOptions
  property_count: 5
  slug: scribetoany-com-transcribe-options
- name: Transcription
  property_count: 10
  slug: scribetoany-com-transcription
- name: Usage
  property_count: 7
  slug: scribetoany-com-usage
jsonld:
- class_count: 4
  name: Scribetoany Com Context
  property_count: 21
  slug: scribetoany-com-context
layout: provider
modified: '2026-11-23'
name: ScribeToAny
nav: Providers
network: true
overview: 'ScribeToAny publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Files API, Me API, Transcriptions API, and 1 more. Tagged areas include Company, Artificial Intelligence, Transcription, Translation, and Audio.


  The ScribeToAny catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ScribeToAny''s developer surface includes support, changelog, engineering blog, pricing, authentication, and 22 more developer resources.'
plans:
- name: ScribeToAny Plans Pricing
  plan_count: 3
  slug: scribetoany-com-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: ScribeToAny API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: scribetoany-com-rules
scopes:
- name: ScribeToAny Scopes
  scope_count: 4
  slug: scribetoany-com-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 15.1
      score: 32.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.48
  coverage:
    artifact_dirs: 24
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 70.6
    developer_ergonomics: 29.7
    discoverability: 73.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ScribeToAny Authentication
  slug: scribetoany-com-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: ScribeToAny Domain Security
  slug: scribetoany-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: scribetoany-com-transcribe-uploaded-file
  slug: scribetoany-com-transcribe-uploaded-file
  url: https://artifacts.apis.io/scribetoany-com/skills/scribetoany-com-transcribe-uploaded-file.md
slug: scribetoany-com
tags:
- Company
- Artificial Intelligence
- Transcription
- Translation
- Audio
website: https://scribetoany.com/
---
