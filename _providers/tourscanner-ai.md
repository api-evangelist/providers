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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.6
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: TourScanner AI Agentic Access
  operation_count: 15
  slug: tourscanner-ai-agentic-access
  summary_line: 15 operations · 6 acting
api_count: 2
apis:
- baseURL: https://tourscanner.ai
  baseurl_source: declared
  description: Unified Tours & Activities API providing search, live availability, and full booking lifecycle.
  name: TourScanner API
  slug: tourscanner-api
- baseURL: https://tourscanner.ai
  baseurl_source: declared
  description: Hosted agent and MCP server
  name: TourScanner AI Agent API
  slug: tourscanner-ai-agent-api
- baseURL: https://tourscanner.ai
  baseurl_source: declared
  description: Live slots and prices from suppliers
  name: TourScanner AI Availability API
  slug: tourscanner-ai-availability-api
- baseURL: https://tourscanner.ai
  baseurl_source: declared
  description: Hold, confirm, status, cancel, amend
  name: TourScanner AI Booking API
  slug: tourscanner-ai-booking-api
- baseURL: https://tourscanner.ai
  baseurl_source: declared
  description: Destinations and activity catalog
  name: TourScanner AI Search API
  slug: tourscanner-ai-search-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/tourscanner-ai/mcp/tourscanner-ai-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/tourscanner-ai-hosted-mcp.yml
- group: design
  href: https://artifacts.apis.io/tourscanner-ai/rules/tourscanner-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/tourscanner-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/tourscanner-ai/json-ld/tourscanner-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tourscanner-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/tourscanner-ai/vocabulary/tourscanner-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tourscanner-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tourscanner-ai/conventions/tourscanner-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tourscanner-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/tourscanner-ai/conventions/tourscanner-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tourscanner-ai-conventions.yml
- group: agent
  href: https://artifacts.apis.io/tourscanner-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tourscanner-ai/data-model/tourscanner-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tourscanner-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/tourscanner-ai/authentication/tourscanner-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tourscanner-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/tourscanner-ai/errors/tourscanner-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tourscanner-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tourscanner-ai/conformance/tourscanner-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tourscanner-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tourscanner-ai/llms/tourscanner-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tourscanner-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/tourscanner-ai/hosts/tourscanner-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tourscanner-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/tourscanner-ai/vendors/tourscanner-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tourscanner-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tourscanner-ai/security/tourscanner-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tourscanner-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tourscanner.ai
- group: docs
  title: ''
  type: Documentation
  url: https://tourscanner.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://tourscanner.ai/api
- group: start
  title: ''
  type: GettingStarted
  url: https://tourscanner.ai/get-started
- group: commercial
  title: ''
  type: Pricing
  url: https://tourscanner.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tourscanner.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tourscanner.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://tourscanner.ai/support
- group: other
  title: ''
  type: X-APIsJSON
  url: https://tourscanner.ai/apis.json
- group: other
  title: ''
  type: APICatalog
  url: https://tourscanner.ai/.well-known/api-catalog
- group: auth
  title: ''
  type: SecurityTxt
  url: https://tourscanner.ai/.well-known/security.txt
- group: operate
  title: ''
  type: ChangeLog
  url: https://tourscanner.ai/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://tourscanner.ai/status
- group: operate
  title: ''
  type: X-StatusAPI
  url: https://tourscanner.ai/api/status
- group: design
  title: ''
  type: X-ProviderSpectral
  url: https://tourscanner.ai/spectral.yaml
- group: agent
  title: ''
  type: X-ProviderLLMsTxt
  url: https://tourscanner.ai/llms.txt
- group: agent
  title: ''
  type: X-ProviderSkill
  url: https://tourscanner.ai/skills/tourscanner/SKILL.md
- group: commercial
  href: https://artifacts.apis.io/tourscanner-ai/terms/tourscanner-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tourscanner-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tourscanner-ai/privacy/tourscanner-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tourscanner-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tourscanner-ai/eligibility/tourscanner-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tourscanner-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tourscanner-ai/ai-preferences/tourscanner-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tourscanner-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tourscanner-ai/data-license/tourscanner-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tourscanner-ai-data-license.yml
created: '2026-10-29'
description: TourScanner AI provides a unified Tours & Activities API, aggregating over 1,000,000 activities from 14 providers across 5,000+ cities and 8 languages. Developers can search, check live availability, and book tours via a simple REST interface, with AI‑enhanced agent capabilities and flexible MCP plans. The platform offers extensive documentation, pricing details, and guides to get started quickly.
image: https://tourscanner.ai/og-image.png
json_schemas:
- name: PostApiAvailabilitySlotsRequest
  property_count: 5
  slug: tourscanner-ai-post-api-availability-slots-request
- name: PostApiBookingConfirmResponse
  property_count: 7
  slug: tourscanner-ai-post-api-booking-confirm-response
- name: PostApiBookingHoldRequest
  property_count: 11
  slug: tourscanner-ai-post-api-booking-hold-request
- name: PostAvailabilitySlotsRequest
  property_count: 5
  slug: tourscanner-ai-post-availability-slots-request
- name: PostBookingConfirmResponse
  property_count: 7
  slug: tourscanner-ai-post-booking-confirm-response
- name: PostBookingHoldRequest
  property_count: 11
  slug: tourscanner-ai-post-booking-hold-request
jsonld:
- class_count: 1
  name: Tourscanner Ai Context
  property_count: 3
  slug: tourscanner-ai-context
layout: provider
modified: '2026-10-29'
name: TourScanner AI
nav: Providers
network: true
overview: 'TourScanner AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including TourScanner API, Agent API, Availability API, and 2 more. Tagged areas include Company, Tours, Activities, and Booking.


  The TourScanner AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TourScanner AI''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, support, changelog, and 30 more developer resources.'
plans:
- name: TourScanner AI Plans Pricing
  plan_count: 0
  slug: tourscanner-ai-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: TourScanner AI Rate Limits
  slug: tourscanner-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: TourScanner AI API Rules
  rule_count: 66
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 4
  slug: tourscanner-ai-rules
score:
  band: developing
  composite: 45.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.12
  coverage:
    artifact_dirs: 34
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -6.2
  facets:
    access_clarity: 40.4
    contract_governance: 35.6
    contract_quality: 53.3
    developer_ergonomics: 27.3
    discoverability: 83.3
    operational_transparency: 38.1
  previous_composite: 51.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 83.3
      derived: 1
      marker_coverage: 16.7
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: falling
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tourscanner-ai/tourscanner-ai-2026-11-03T144924.png
security:
- kind: authentication
  name: TourScanner AI Authentication
  slug: tourscanner-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: TourScanner AI Domain Security
  slug: tourscanner-ai-domain-security
  summary_line: TLSv1.3
skill_count: 4
skills:
- name: tourscanner-ai-availability-check
  slug: tourscanner-ai-availability-check
- name: tourscanner-ai-booking-flow
  slug: tourscanner-ai-booking-flow
- name: search-activities
  slug: tourscanner-ai-search-activities
- name: search-activities
  slug: tourscanner-ai-search
slug: tourscanner-ai
tags:
- Company
- Tours
- Activities
- Booking
website: https://tourscanner.ai
---
