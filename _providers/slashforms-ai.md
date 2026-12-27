---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: SlashForms Agentic Access
  operation_count: 47
  slug: slashforms-ai-agentic-access
  summary_line: 47 operations · 23 acting
api_count: 1
apis:
- baseURL: https://api.slashforms.ai
  baseurl_source: declared
  description: The Check Ins API from SlashForms, for check ins.
  name: SlashForms Check Ins API
  slug: slashforms-ai-check-ins-api
- baseURL: https://api.slashforms.ai
  baseurl_source: declared
  description: The Documents API from SlashForms, for documents.
  name: SlashForms Documents API
  slug: slashforms-ai-documents-api
- baseURL: https://api.slashforms.ai
  baseurl_source: declared
  description: The Events API from SlashForms, for events.
  name: SlashForms Events API
  slug: slashforms-ai-events-api
- baseURL: https://api.slashforms.ai
  baseurl_source: declared
  description: The Exports API from SlashForms, for exports.
  name: SlashForms Exports API
  slug: slashforms-ai-exports-api
- baseURL: https://api.slashforms.ai
  baseurl_source: declared
  description: The Form Specs API from SlashForms, for form specs.
  name: SlashForms Form Specs API
  slug: slashforms-ai-form-specs-api
- baseURL: https://api.slashforms.ai
  baseurl_source: declared
  description: The Forms API from SlashForms, for forms.
  name: SlashForms Forms API
  slug: slashforms-ai-forms-api
- baseURL: https://api.slashforms.ai
  baseurl_source: declared
  description: The Pages API from SlashForms, for pages.
  name: SlashForms Pages API
  slug: slashforms-ai-pages-api
- baseURL: https://api.slashforms.ai
  baseurl_source: declared
  description: The Path Mounts API from SlashForms, for path mounts.
  name: SlashForms Path Mounts API
  slug: slashforms-ai-path-mounts-api
- baseURL: https://api.slashforms.ai
  baseurl_source: declared
  description: The Submissions API from SlashForms, for submissions.
  name: SlashForms Submissions API
  slug: slashforms-ai-submissions-api
- baseURL: https://api.slashforms.ai
  baseurl_source: declared
  description: The Webhooks API from SlashForms, for webhooks.
  name: SlashForms Webhooks API
  slug: slashforms-ai-webhooks-api
artifact_total: 26
asyncapis:
- description: ''
  name: Slashforms Ai Webhooks
  slug: slashforms-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/slashforms-ai/capabilities/slashforms-ai-capability-edges.yml
  title: SlashForms Business Capability Map
  type: CapabilityMap
  url: capabilities/slashforms-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/slashforms-ai/agentic-access/slashforms-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/slashforms-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/slashforms-ai/rate-limits/slashforms-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/slashforms-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/slashforms-ai/plans/slashforms-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/slashforms-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/slashforms-ai/rules/slashforms-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/slashforms-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/slashforms-ai/json-ld/slashforms-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/slashforms-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/slashforms-ai/vocabulary/slashforms-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/slashforms-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/slashforms-ai/asyncapi/slashforms-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/slashforms-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/slashforms-ai/data-model/slashforms-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/slashforms-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/slashforms-ai/changelog/slashforms-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/slashforms-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/slashforms-ai/conventions/slashforms-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/slashforms-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/slashforms-ai/conventions/slashforms-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/slashforms-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://slashforms.ai/security/
- group: auth
  href: https://artifacts.apis.io/slashforms-ai/authentication/slashforms-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/slashforms-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/slashforms-ai/errors/slashforms-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/slashforms-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/slashforms-ai/conformance/slashforms-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/slashforms-ai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/slashforms-ai/well-known/slashforms-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/slashforms-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/slashforms-ai/well-known/slashforms-ai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/slashforms-ai-api-security.txt
- group: agent
  href: https://artifacts.apis.io/slashforms-ai/well-known/slashforms-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/slashforms-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/slashforms-ai/hosts/slashforms-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/slashforms-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/slashforms-ai/vendors/slashforms-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/slashforms-ai-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://slashforms.ai/integrations/webhook
- group: commercial
  title: ''
  type: TermsOfService
  url: https://slashforms.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://slashforms.ai/support
- group: auth
  title: ''
  type: Security
  url: https://slashforms.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://slashforms.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://slashforms.ai/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://slashforms.ai/docs/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://slashforms.ai/docs/api/create-form
- group: auth
  href: https://artifacts.apis.io/slashforms-ai/security/slashforms-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/slashforms-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/slashforms-ai/security/slashforms-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/slashforms-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/slashforms-ai/security/slashforms-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slashforms-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://slashforms.ai
- group: docs
  title: ''
  type: Documentation
  url: https://slashforms.ai/docs/quickstart
created: '2026-12-09'
description: SlashForms provides a no‑code platform that lets businesses create landing pages, forms, and automated follow‑up workflows in a single interface. Marketers can capture leads, small businesses can take bookings and orders, and teams can manage hiring pipelines, all without writing code. The service includes integrations with ad platforms, payment processors, and productivity tools, offering real‑time analytics and customizable email notifications. SlashForms aims to simplify data collection and conversion tracking while eliminating fees on payments and bookings.
image: https://slashforms.ai/og-image.png
json_schemas:
- name: FormAnalytics
  property_count: 6
  slug: slashforms-ai-form-analytics
- name: PageAnalytics
  property_count: 6
  slug: slashforms-ai-page-analytics
- name: ResponseTimes
  property_count: 11
  slug: slashforms-ai-response-times
- name: Submission
  property_count: 22
  slug: slashforms-ai-submission
- name: WebhookDelivery
  property_count: 11
  slug: slashforms-ai-webhook-delivery
- name: WebhookEndpoint
  property_count: 11
  slug: slashforms-ai-webhook-endpoint
jsonld:
- class_count: 44
  name: Slashforms Ai Context
  property_count: 194
  slug: slashforms-ai-context
layout: provider
modified: '2026-12-09'
name: SlashForms
nav: Providers
network: true
overview: 'SlashForms publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Check Ins API, Documents API, Events API, and 7 more. Tagged areas include Company, No-Code, Forms, Lead Generation, and Booking.


  The SlashForms catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SlashForms'' developer surface includes changelog, authentication, support, pricing, API reference, documentation, and 28 more developer resources.'
plans:
- name: SlashForms Plans Pricing
  plan_count: 3
  slug: slashforms-ai-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 3
  name: SlashForms Rate Limits
  slug: slashforms-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: SlashForms API Rules
  rule_count: 52
  severity_counts:
    error: 37
    hint: 0
    info: 4
    warn: 11
  slug: slashforms-ai-rules
score:
  band: strong
  composite: 58.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.02
  coverage:
    artifact_dirs: 24
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 74.0
    developer_ergonomics: 32.6
    discoverability: 76.8
    operational_transparency: 59.5
  previous_composite: 58.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SlashForms Authentication
  slug: slashforms-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SlashForms Domain Security
  slug: slashforms-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SlashForms Vulnerability Disclosure
  slug: slashforms-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: SlashForms Trust Center
  slug: slashforms-ai-trust-center
  summary_line: SOC 2
slug: slashforms-ai
tags:
- Company
- No-Code
- Forms
- Lead Generation
- Booking
website: https://slashforms.ai
---
