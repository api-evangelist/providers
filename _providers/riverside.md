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
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Riverside Agentic Access
  operation_count: 12
  slug: riverside-agentic-access
  summary_line: 12 operations · 3 acting
api_count: 1
apis:
- baseURL: https://platform.riverside.fm
  baseurl_source: declared
  description: Export file management and downloads
  name: Riverside Exports API
  phrasing_intents:
  - id: listAllExports
    intent: List all exports in the workspace
    question: Which exports have been created in my workspace?
  - id: getExport
    intent: Get an export
    question: How do I check the status of one export?
  - id: deleteExport
    intent: Delete an export
    question: Can I permanently delete an export?
  - id: downloadExportFile
    intent: Download an exported file
    question: How do I download the file from an export?
  phrasing_ops: 4
  slug: riverside-exports-api
- baseURL: https://platform.riverside.fm
  baseurl_source: declared
  description: Production workspace organization
  name: Riverside Productions API
  phrasing_intents:
  - id: listWorkspace
    intent: List productions in my workspace
    question: Which recordings and projects are in my workspace?
  phrasing_ops: 1
  slug: riverside-productions-api
- baseURL: https://platform.riverside.fm
  baseurl_source: declared
  description: Recording management and retrieval
  name: Riverside Recordings API
  phrasing_intents:
  - id: listAllRecordings
    intent: List all recordings in a workspace
    question: Which recordings exist across my whole workspace?
  - id: getRecording
    intent: Get a single recording and its tracks
    question: How do I see the tracks and metadata of one recording?
  - id: deleteRecording
    intent: Permanently delete a recording
    question: How do I permanently remove a recording and its files?
  - id: downloadFile
    intent: Download a specific recording track file
    question: How do I download one track file from a recording?
  - id: downloadTranscriptionFile
    intent: Download a recording's transcription
    question: How do I download the transcription for a recording?
  phrasing_ops: 5
  slug: riverside-recordings-api
- baseURL: https://platform.riverside.fm
  baseurl_source: declared
  description: Webinar registration management
  name: Riverside Webinars API
  phrasing_intents:
  - id: createWebinarRegistrant
    intent: Register a participant for a webinar
    question: How do I sign a participant up for a webinar?
  - id: getRegistrants
    intent: List registrants of a webinar
    question: Who has registered for a webinar?
  phrasing_ops: 2
  slug: riverside-webinars-api
artifact_total: 29
asyncapis:
- description: ''
  name: Riverside Webhooks
  slug: riverside-webhooks
collections:
- collection_type: postman
  name: Riverside Business Exports API
  slug: postman-riverside-exports-api
- collection_type: postman
  name: Riverside Business Exports Productions API
  slug: postman-riverside-productions-api
- collection_type: postman
  name: Riverside Business Exports Recordings API
  slug: postman-riverside-recordings-api
- collection_type: postman
  name: Riverside Business Exports Webinars API
  slug: postman-riverside-webinars-api
- collection_type: open
  name: Riverside Business API
  slug: open-riverside-business
- collection_type: open
  name: Riverside Business Exports API
  slug: open-riverside-exports-api
- collection_type: open
  name: Riverside Business Exports Productions API
  slug: open-riverside-productions-api
- collection_type: open
  name: Riverside Business Exports Recordings API
  slug: open-riverside-recordings-api
- collection_type: open
  name: Riverside Business Exports Webinars API
  slug: open-riverside-webinars-api
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://riverside.com/terms-conditions
- group: design
  href: https://artifacts.apis.io/riverside/rules/riverside-rules.yml
  title: ''
  type: Spectral
  url: rules/riverside-rules.yml
- group: design
  href: https://artifacts.apis.io/riverside/rules/riverside-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/riverside-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/riverside/rules/riverside-business-rules.yml
  title: ''
  type: Spectral
  url: rules/riverside-business-rules.yml
- group: design
  href: https://artifacts.apis.io/riverside/json-ld/riverside-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/riverside-context.jsonld
- group: design
  href: https://artifacts.apis.io/riverside/vocabulary/riverside-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/riverside-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/riverside/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/riverside/asyncapi/riverside-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/riverside-webhooks.yml
- group: design
  href: https://artifacts.apis.io/riverside/data-model/riverside-data-model.yml
  title: ''
  type: DataModel
  url: data-model/riverside-data-model.yml
- group: design
  href: https://artifacts.apis.io/riverside/errors/riverside-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/riverside-problem-types.yml
- group: design
  href: https://artifacts.apis.io/riverside/conformance/riverside-conformance.yml
  title: ''
  type: Conformance
  url: conformance/riverside-conformance.yml
- group: other
  href: https://artifacts.apis.io/riverside/overlays/riverside-exports-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/riverside-exports-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/riverside/llms/riverside-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/riverside-llms.txt
- group: other
  href: https://artifacts.apis.io/riverside/a2a/riverside-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/riverside-a2a.yml
- group: agent
  href: https://artifacts.apis.io/riverside/well-known/riverside-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/riverside-well-known.yml
- group: other
  href: https://artifacts.apis.io/riverside/hosts/riverside-hosts.yml
  title: ''
  type: Hosts
  url: hosts/riverside-hosts.yml
- group: build
  href: https://artifacts.apis.io/riverside/integrations/riverside-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/riverside-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/riverside/vendors/riverside-vendors.yml
  title: ''
  type: Vendors
  url: vendors/riverside-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.riverside.fm/quickstart
- group: other
  href: https://artifacts.apis.io/riverside/capabilities/riverside-capability-edges.yml
  title: Riverside Business Capability Map
  type: CapabilityMap
  url: capabilities/riverside-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/riverside/plans/riverside-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/riverside-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/riverside/rate-limits/riverside-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/riverside-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/riverside/finops/riverside-finops.yml
  title: ''
  type: FinOps
  url: finops/riverside-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/riverside/overview
- group: agent
  href: https://artifacts.apis.io/riverside/agentic-access/riverside-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/riverside-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/riverside/security/riverside-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/riverside-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/riverside/authentication/riverside-authentication.yml
  title: ''
  type: Authentication
  url: authentication/riverside-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/riversidefm
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/the-riverside-company
- group: company
  title: ''
  type: Website
  url: https://riverside.fm
- group: docs
  title: ''
  type: Documentation
  url: https://docs.riverside.fm/
- group: operate
  title: ''
  type: Support
  url: https://support.riverside.fm
- group: commercial
  title: ''
  type: Pricing
  url: https://riverside.fm/pricing
- group: company
  title: ''
  type: Blog
  url: https://riverside.fm/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://riverside.fm/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://riverside.fm/login
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.riverside.fm/llms.txt
- group: other
  href: https://artifacts.apis.io/riverside/privacy/riverside-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/riverside-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/riversidefm/riverside-mcp-public
created: '2026-03-16'
description: Riverside is a professional podcast and video recording platform that enables remote studio-quality recording, AI-powered editing, and publishing. The Riverside Business API provides programmatic access to recordings, productions, studios, projects, exports, transcriptions, and webinar management for enterprise podcast production workflows. API access is available on Business plan only.
examples:
- key_count: 2
  name: Riverside List Recordings Example
  slug: riverside-list-recordings-example
finops:
- has_sources: true
  method: derived
  name: Riverside Finops
  primary_unit: subscription
  service_category: ''
  slug: riverside-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/riverside.png
json_schemas:
- name: Riverside Recording
  property_count: 10
  slug: riverside-recording
json_structures:
- name: Riverside Recording Structure
  property_count: 0
  slug: riverside-recording-structure
jsonld:
- class_count: 25
  name: Riverside Context
  property_count: 0
  slug: riverside-context
layout: provider
modified: '2026-05-19'
name: Riverside
nav: Providers
network: true
overview: 'Riverside publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Exports API, Productions API, Recordings API, and 1 more. Tagged areas include Podcasts, Video Recording, Media, Content Creation, and Audio.


  The Riverside catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Riverside''s developer surface includes getting-started guide, authentication, documentation, support, pricing, engineering blog, and 33 more developer resources.'
plans:
- name: Riverside Plans Pricing
  plan_count: 5
  slug: riverside-plans-pricing
- name: Riverside Price Estimates
  plan_count: 0
  slug: riverside-price-estimates
random_paper: 13
rate_limits:
- limit_count: 5
  name: Riverside Rate Limits
  slug: riverside-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Riverside — business rules
  rule_count: 11
  severity_counts:
    error: 3
    hint: 0
    info: 4
    warn: 4
  slug: riverside-business-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Riverside — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: riverside-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Riverside API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: riverside-rules
score:
  band: developing
  composite: 49.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.36
  coverage:
    artifact_dirs: 41
    catalog_earned: 72.9
    catalog_earned_first_party: 12.0
    catalog_gap: 42.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 67.3
    developer_ergonomics: 42.4
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 49.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/riverside/riverside-2026-06-20T193133.png
security:
- kind: authentication
  name: Riverside Authentication
  slug: riverside-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Riverside Domain Security
  slug: riverside-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: riverside-webinar-registrant-flow
  slug: riverside-webinar-registrant-flow
  url: https://artifacts.apis.io/riverside/skills/riverside-webinar-registrant-flow.md
slug: riverside
tags:
- Podcasts
- Video Recording
- Media
- Content Creation
- Audio
website: https://riverside.fm
---
