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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: BugTape API provides endpoints for error tracking, log ingestion, and integration with AI coding agents. Documentation is available at the API reference page.
  name: BugTape API
  slug: bugtape-api
- baseURL: https://app.bugtape.ai
  baseurl_source: declared
  conformant_ops: 4
  description: 'BugTape API as documented publicly: 87 operations. Contract generated from the documentation by API Evangelist (2026-11-03); not the provider''s own document.'
  name: BugTape API
  slug: bugtape-ai-api
artifact_total: 16
asyncapis:
- description: ''
  name: Bugtape Ai Webhooks
  slug: bugtape-ai-webhooks
common:
- group: docs
  title: ''
  type: APIReference
  url: https://bugtape.ai/docs/api-reference/
- group: commercial
  href: https://artifacts.apis.io/bugtape-ai/plans/bugtape-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bugtape-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bugtape-ai/rules/bugtape-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/bugtape-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/bugtape-ai/json-ld/bugtape-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bugtape-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/bugtape-ai/vocabulary/bugtape-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bugtape-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bugtape-ai/asyncapi/bugtape-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bugtape-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/bugtape-ai/data-model/bugtape-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bugtape-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/bugtape-ai/changelog/bugtape-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bugtape-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/bugtape-ai/security/bugtape-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/bugtape-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bugtape-ai/authentication/bugtape-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bugtape-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/bugtape-ai/conformance/bugtape-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bugtape-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bugtape-ai/llms/bugtape-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bugtape-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/bugtape-ai/well-known/bugtape-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bugtape-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/bugtape-ai/well-known/bugtape-ai-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bugtape-ai-app-security.txt
- group: auth
  href: https://artifacts.apis.io/bugtape-ai/well-known/bugtape-ai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bugtape-ai-api-security.txt
- group: agent
  href: https://artifacts.apis.io/bugtape-ai/well-known/bugtape-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bugtape-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/bugtape-ai/hosts/bugtape-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bugtape-ai-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://bugtape.ai/trust/
- group: operate
  title: ''
  type: Support
  url: https://bugtape.ai/help/delete-your-data/
- group: start
  title: ''
  type: Sandbox
  url: https://app.bugtape.ai/console/
- group: operate
  title: ''
  type: Roadmap
  url: https://bugtape.ai/roadmap/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://bugtape.ai/developers/
- group: operate
  title: ''
  type: ChangeLog
  url: https://bugtape.ai/changelog/
- group: auth
  href: https://artifacts.apis.io/bugtape-ai/security/bugtape-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bugtape-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bugtape-ai/security/bugtape-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bugtape-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bugtape.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://bugtape.ai/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://bugtape.ai/docs/quickstart/
- group: commercial
  title: ''
  type: Pricing
  url: https://bugtape.ai/pricing/
- group: company
  title: ''
  type: Blog
  url: https://bugtape.ai/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bugtape.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bugtape.ai/privacy/
- group: commercial
  href: https://artifacts.apis.io/bugtape-ai/terms/bugtape-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bugtape-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bugtape-ai/privacy/bugtape-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bugtape-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bugtape-ai/compliance/bugtape-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bugtape-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/bugtape-ai/eligibility/bugtape-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bugtape-ai-eligibility.yml
coverage:
  detail: API reference page returns a large HTML shell with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://bugtape.ai/docs/api-reference/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-03'
description: BugTape provides error tracking tailored for AI coding agents, capturing bugs, request data, console output, and stack traces before tickets are filed. It offers a synthetic data console, replay capabilities, and integrates with development workflows to automatically generate pull requests fixing issues. The platform includes a free tier for initial projects, detailed documentation, pricing plans, and a roadmap, aiming to streamline debugging for developers and AI agents alike.
finops:
- has_sources: true
  method: derived
  name: BugTape Finops
  primary_unit: subscription
  service_category: ''
  slug: bugtape-ai-finops
  template: false
image: https://bugtape.ai/assets/film/builders-social.jpg
json_schemas:
- name: PostClaimsCompleteRequest
  property_count: 7
  slug: bugtape-ai-post-claims-complete-request
- name: PostDevicesRequest
  property_count: 10
  slug: bugtape-ai-post-devices-request
- name: PostV1IngestPresenceRequest
  property_count: 11
  slug: bugtape-ai-post-v1-ingest-presence-request
- name: PostV1IngestRequest
  property_count: 21
  slug: bugtape-ai-post-v1-ingest-request
- name: PostV1IngestResponse
  property_count: 6
  slug: bugtape-ai-post-v1-ingest-response
- name: PostVerificationPromoteRequest
  property_count: 8
  slug: bugtape-ai-post-verification-promote-request
jsonld:
- class_count: 101
  name: Bugtape Ai Context
  property_count: 164
  slug: bugtape-ai-context
layout: provider
modified: '2026-11-03'
name: BugTape
nav: Providers
network: true
overview: 'BugTape is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Error Tracking, AI Agents, Developer Tools, and Software-as-a-Service.


  The BugTape catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  BugTape''s developer surface includes API reference, changelog, authentication, support, sandbox, documentation, getting-started guide, and 29 more developer resources.'
plans:
- name: BugTape Plans Pricing
  plan_count: 3
  slug: bugtape-ai-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: BugTape API Rules
  rule_count: 48
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 6
  slug: bugtape-ai-rules
score:
  band: strong
  composite: 55.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    base: 52.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.36
  coverage:
    artifact_dirs: 32
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 62.8
    discoverability: 75.0
    operational_transparency: 35.7
  previous_composite: 55.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BugTape Authentication
  slug: bugtape-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: BugTape Domain Security
  slug: bugtape-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: BugTape Vulnerability Disclosure
  slug: bugtape-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bugtape-ai
tags:
- Company
- Error Tracking
- AI Agents
- Developer Tools
- Software-as-a-Service
website: https://bugtape.ai/
---
