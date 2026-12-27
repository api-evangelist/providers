---
access_model:
  confidence: medium
  label: Paid · Requires approval
  onboarding: approval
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Tamloot Agentic Access
  operation_count: 37
  slug: tamloot-cc-agentic-access
  summary_line: 37 operations · 10 acting
api_count: 2
apis:
- baseURL: https://api.tamloot.cc
  baseurl_source: declared
  description: The Account API from Tamloot, for account.
  name: Tamloot Account API
  slug: tamloot-cc-account-api
- baseURL: https://api.tamloot.cc
  baseurl_source: declared
  description: The Changes API from Tamloot, for changes.
  name: Tamloot Changes API
  slug: tamloot-cc-changes-api
- baseURL: https://api.tamloot.cc
  baseurl_source: declared
  description: The Contacts API from Tamloot, for contacts.
  name: Tamloot Contacts API
  slug: tamloot-cc-contacts-api
- baseURL: https://api.tamloot.cc/v1
  baseurl_source: declared
  description: The Health API from Tamloot, for health.
  name: Tamloot Health API
  slug: tamloot-cc-health-api
- baseURL: https://api.tamloot.cc/v1
  baseurl_source: declared
  description: The Me API from Tamloot, for me.
  name: Tamloot Me API
  slug: tamloot-cc-me-api
- baseURL: https://api.tamloot.cc/v1
  baseurl_source: declared
  description: The Notes API from Tamloot, for notes.
  name: Tamloot Notes API
  slug: tamloot-cc-notes-api
- baseURL: https://api.tamloot.cc
  baseurl_source: declared
  description: The Read API API from Tamloot, for read api.
  name: Tamloot Read API
  slug: tamloot-cc-read-api-api
- baseURL: https://api.tamloot.cc
  baseurl_source: declared
  description: The Service API from Tamloot, for service.
  name: Tamloot Service API
  slug: tamloot-cc-service-api
- baseURL: https://api.tamloot.cc/v1
  baseurl_source: declared
  description: The Sessions API from Tamloot, for sessions.
  name: Tamloot Sessions API
  slug: tamloot-cc-sessions-api
- baseURL: https://api.tamloot.cc
  baseurl_source: declared
  description: The Tasks API from Tamloot, for tasks.
  name: Tamloot Tasks API
  slug: tamloot-cc-tasks-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/tamloot-cc/capabilities/tamloot-cc-capability-edges.yml
  title: Tamloot Business Capability Map
  type: CapabilityMap
  url: capabilities/tamloot-cc-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tamloot-cc/agentic-access/tamloot-cc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tamloot-cc-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tamloot-cc/plans/tamloot-cc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tamloot-cc-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tamloot-cc/rules/tamloot-cc-rules.yml
  title: ''
  type: Spectral
  url: rules/tamloot-cc-rules.yml
- group: design
  href: https://artifacts.apis.io/tamloot-cc/json-ld/tamloot-cc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tamloot-cc-context.jsonld
- group: design
  href: https://artifacts.apis.io/tamloot-cc/vocabulary/tamloot-cc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tamloot-cc-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tamloot-cc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tamloot-cc/data-model/tamloot-cc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tamloot-cc-data-model.yml
- group: design
  href: https://artifacts.apis.io/tamloot-cc/conventions/tamloot-cc-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tamloot-cc-conventions.yml
- group: design
  href: https://artifacts.apis.io/tamloot-cc/conventions/tamloot-cc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tamloot-cc-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.tamloot.cc/en
- group: auth
  href: https://artifacts.apis.io/tamloot-cc/authentication/tamloot-cc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tamloot-cc-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://tamloot.cc/en/docs/developers/api
- group: design
  href: https://artifacts.apis.io/tamloot-cc/lifecycle/tamloot-cc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tamloot-cc-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tamloot-cc/errors/tamloot-cc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tamloot-cc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tamloot-cc/conformance/tamloot-cc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tamloot-cc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tamloot-cc/llms/tamloot-cc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tamloot-cc-llms.txt
- group: agent
  href: https://artifacts.apis.io/tamloot-cc/well-known/tamloot-cc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tamloot-cc-well-known.yml
- group: other
  href: https://artifacts.apis.io/tamloot-cc/hosts/tamloot-cc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tamloot-cc-hosts.yml
- group: other
  href: https://artifacts.apis.io/tamloot-cc/vendors/tamloot-cc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tamloot-cc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tamloot.cc/en/terms
- group: operate
  title: ''
  type: Support
  url: https://tamloot.cc/en/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tamloot.cc/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://tamloot.cc/en/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Tamloot-cc
- group: docs
  title: ''
  type: Documentation
  url: https://tamloot.cc/en/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tamloot.cc/en/developers
- group: company
  title: ''
  type: Blog
  url: https://tamloot.cc/en/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://tamloot.cc/en/docs/mcp-server
- group: docs
  title: ''
  type: APIReference
  url: https://tamloot.cc/en/docs/developers/api-reference
- group: auth
  href: https://artifacts.apis.io/tamloot-cc/security/tamloot-cc-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tamloot-cc-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tamloot-cc/security/tamloot-cc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tamloot-cc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tamloot.cc/
created: '2026-11-26'
description: Tamloot provides an AI‑powered CRM that automatically captures, organizes, and recalls business conversations. It integrates with tools like Zoom, Google Meet, Gmail, and WhatsApp, offering features such as automatic note‑taking, AI‑driven business assistance, and a secure, private data vault. Designed for sales teams, consultants, therapists, and small businesses, Tamloot helps turn scattered communication into a living relationship history, enabling better follow‑ups, insights, and productivity.
image: https://tamloot.cc/og-image-en-v2.png
json_schemas:
- name: ContactCreate
  property_count: 3
  slug: tamloot-cc-contact-create
- name: ContactNoteCreate
  property_count: 1
  slug: tamloot-cc-contact-note-create
- name: ContactUpdate
  property_count: 3
  slug: tamloot-cc-contact-update
- name: WriteResult
  property_count: 1
  slug: tamloot-cc-write-result
jsonld:
- class_count: 17
  name: Tamloot Cc Context
  property_count: 44
  slug: tamloot-cc-context
layout: provider
modified: '2026-11-26'
name: Tamloot
nav: Providers
network: true
overview: 'Tamloot publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Changes API, Contacts API, and 7 more. Tagged areas include Artificial Intelligence, CRM, Business, Productivity, and Small Business.


  The Tamloot catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tamloot''s developer surface includes authentication, support, pricing, documentation, engineering blog, getting-started guide, API reference, and 26 more developer resources.'
plans:
- name: Tamloot Plans Pricing
  plan_count: 1
  slug: tamloot-cc-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Tamloot API Rules
  rule_count: 51
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 9
  slug: tamloot-cc-rules
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.63
  coverage:
    artifact_dirs: 27
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 68.1
    developer_ergonomics: 57.6
    discoverability: 83.9
    operational_transparency: 11.9
  previous_composite: 52.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Tamloot Authentication
  slug: tamloot-cc-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Tamloot Domain Security
  slug: tamloot-cc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tamloot Trust Center
  slug: tamloot-cc-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 1
skills:
- name: tamloot-cc-create-contact-with-note
  slug: tamloot-cc-create-contact-with-note
  url: https://artifacts.apis.io/tamloot-cc/skills/tamloot-cc-create-contact-with-note.md
slug: tamloot-cc
tags:
- Artificial Intelligence
- CRM
- Business
- Productivity
- Small Business
website: https://tamloot.cc/
---
