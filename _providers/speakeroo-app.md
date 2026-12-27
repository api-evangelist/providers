---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Speakeroo Agentic Access
  operation_count: 10
  slug: speakeroo-app-agentic-access
  summary_line: 10 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.speakeroo.app
  baseurl_source: declared
  description: The Filler Words API from Speakeroo — 1 operation(s) for filler words.
  name: Speakeroo Filler Words API
  slug: speakeroo-app-filler-words-api
- baseURL: https://api.speakeroo.app
  baseurl_source: declared
  description: The Me API from Speakeroo — 1 operation(s) for me.
  name: Speakeroo Me API
  slug: speakeroo-app-me-api
- baseURL: https://api.speakeroo.app
  baseurl_source: declared
  description: The Pronunciations API from Speakeroo — 1 operation(s) for pronunciations.
  name: Speakeroo Pronunciations API
  slug: speakeroo-app-pronunciations-api
- baseURL: https://api.speakeroo.app
  baseurl_source: declared
  description: The Recordings API from Speakeroo — 1 operation(s) for recordings.
  name: Speakeroo Recordings API
  slug: speakeroo-app-recordings-api
- baseURL: https://api.speakeroo.app
  baseurl_source: declared
  description: The Rubric API from Speakeroo — 1 operation(s) for rubric.
  name: Speakeroo Rubric API
  slug: speakeroo-app-rubric-api
- baseURL: https://api.speakeroo.app
  baseurl_source: declared
  description: The Sessions API from Speakeroo — 2 operation(s) for sessions.
  name: Speakeroo Sessions API
  slug: speakeroo-app-sessions-api
- baseURL: https://api.speakeroo.app
  baseurl_source: declared
  description: The Topics API from Speakeroo — 1 operation(s) for topics.
  name: Speakeroo Topics API
  slug: speakeroo-app-topics-api
- baseURL: https://api.speakeroo.app
  baseurl_source: declared
  description: The Transcripts API from Speakeroo — 2 operation(s) for transcripts.
  name: Speakeroo Transcripts API
  slug: speakeroo-app-transcripts-api
artifact_total: 23
asyncapis:
- description: ''
  name: Speakeroo App Webhooks
  slug: speakeroo-app-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/speakeroo-app/agentic-access/speakeroo-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/speakeroo-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/speakeroo-app/plans/speakeroo-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/speakeroo-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/speakeroo-app/rules/speakeroo-app-rules.yml
  title: ''
  type: Spectral
  url: rules/speakeroo-app-rules.yml
- group: design
  href: https://artifacts.apis.io/speakeroo-app/json-ld/speakeroo-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/speakeroo-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/speakeroo-app/vocabulary/speakeroo-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/speakeroo-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/speakeroo-app/asyncapi/speakeroo-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/speakeroo-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/speakeroo-app/data-model/speakeroo-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/speakeroo-app-data-model.yml
- group: auth
  href: https://artifacts.apis.io/speakeroo-app/authentication/speakeroo-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/speakeroo-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/speakeroo-app/errors/speakeroo-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/speakeroo-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/speakeroo-app/conformance/speakeroo-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/speakeroo-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/speakeroo-app/llms/speakeroo-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/speakeroo-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/speakeroo-app/well-known/speakeroo-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/speakeroo-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/speakeroo-app/hosts/speakeroo-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/speakeroo-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/speakeroo-app/vendors/speakeroo-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/speakeroo-app-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://speakeroo.app/security
- group: other
  title: ''
  type: Leadership
  url: https://speakeroo.app/team
- group: start
  title: ''
  type: GettingStarted
  url: https://speakeroo.app/team/guides/get-started
- group: docs
  title: ''
  type: Documentation
  url: https://speakeroo.app/team/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.speakeroo.app</code
- group: docs
  title: ''
  type: APIReference
  url: https://speakeroo.app/llms.txt
- group: auth
  href: https://artifacts.apis.io/speakeroo-app/security/speakeroo-app-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/speakeroo-app-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/speakeroo-app/security/speakeroo-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/speakeroo-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/speakeroo-app/security/speakeroo-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/speakeroo-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://speakeroo.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://speakeroo.app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://speakeroo.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://speakeroo.app/privacy
created: '2026-11-25'
description: Speakeroo provides a free AI-powered speaking coach that helps users improve English speaking skills through various practice modes such as shadowing, conversation, impromptu speaking, and recording. The platform offers personalized feedback on pronunciation, fluency, pace, grammar, vocabulary, and confidence, supporting use cases like meetings, interviews, presentations, and language exams. It targets individuals, teams, and educators, offering a web-based interface and mobile apps for iPhone and Android.
image: https://speakeroo.app/og-image.png
json_schemas:
- name: AnalyzeRecordingResponse
  property_count: 12
  slug: speakeroo-app-analyze-recording-response
- name: AnalyzeTranscriptRequest
  property_count: 3
  slug: speakeroo-app-analyze-transcript-request
- name: AnalyzeTranscriptResponse
  property_count: 7
  slug: speakeroo-app-analyze-transcript-response
- name: GetSessionResponse
  property_count: 12
  slug: speakeroo-app-get-session-response
- name: ListSessionsResponse
  property_count: 2
  slug: speakeroo-app-list-sessions-response
- name: RefineTranscriptResponse
  property_count: 3
  slug: speakeroo-app-refine-transcript-response
jsonld:
- class_count: 15
  name: Speakeroo App Context
  property_count: 43
  slug: speakeroo-app-context
layout: provider
modified: '2026-11-25'
name: Speakeroo
nav: Providers
network: true
overview: 'Speakeroo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Filler Words API, Me API, Pronunciations API, and 5 more. Tagged areas include Artificial Intelligence, Speaking Coach, English Learning, Free, and Web App.


  The Speakeroo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Speakeroo''s developer surface includes authentication, getting-started guide, documentation, API reference, pricing, and 22 more developer resources.'
plans:
- name: Speakeroo Plans Pricing
  plan_count: 3
  slug: speakeroo-app-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Speakeroo API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: speakeroo-app-rules
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.4
  coverage:
    artifact_dirs: 21
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 35.6
    contract_quality: 79.7
    developer_ergonomics: 44.2
    discoverability: 85.7
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Speakeroo Authentication
  slug: speakeroo-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Speakeroo Domain Security
  slug: speakeroo-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Speakeroo Vulnerability Disclosure
  slug: speakeroo-app-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Speakeroo Trust Center
  slug: speakeroo-app-trust-center
  summary_line: trust center published
slug: speakeroo-app
tags:
- Artificial Intelligence
- Speaking Coach
- English Learning
- Free
- Web App
website: https://speakeroo.app/
---
