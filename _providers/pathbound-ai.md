---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Pathbound AI offers REST and streaming APIs for contacts, companies, deals, events, and more. Documentation is at https://pathbound.ai/docs/api/overview.
  name: Pathbound AI API
  slug: pathbound-ai-api-2
- baseURL: https://api.pathbound.ai
  baseurl_source: declared
  description: 'Pathbound AI API as documented publicly: 28 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: Pathbound AI API
  slug: pathbound-ai-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/pathbound-ai/capabilities/pathbound-ai-capability-edges.yml
  title: Pathbound AI Business Capability Map
  type: CapabilityMap
  url: capabilities/pathbound-ai-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/pathbound-ai/rules/pathbound-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/pathbound-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/pathbound-ai/json-ld/pathbound-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pathbound-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/pathbound-ai/vocabulary/pathbound-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pathbound-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pathbound-ai/data-model/pathbound-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pathbound-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/pathbound-ai/conventions/pathbound-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pathbound-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://pathbound.ai/trust
- group: auth
  title: ''
  type: Security
  url: https://pathbound.ai/security
- group: auth
  href: https://artifacts.apis.io/pathbound-ai/authentication/pathbound-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pathbound-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/pathbound-ai/conformance/pathbound-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pathbound-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pathbound-ai/llms/pathbound-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pathbound-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/pathbound-ai/well-known/pathbound-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pathbound-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/pathbound-ai/well-known/pathbound-ai-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pathbound-ai-app-security.txt
- group: agent
  href: https://artifacts.apis.io/pathbound-ai/well-known/pathbound-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pathbound-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/pathbound-ai/hosts/pathbound-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pathbound-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/pathbound-ai/vendors/pathbound-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pathbound-ai-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pathbound.ai/
- group: start
  title: ''
  type: SignUp
  url: https://app.pathbound.ai/signup?provider=claude
- group: auth
  href: https://artifacts.apis.io/pathbound-ai/security/pathbound-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pathbound-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pathbound-ai/security/pathbound-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pathbound-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pathbound-ai/security/pathbound-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pathbound-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pathbound.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://pathbound.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://pathbound.ai/docs/api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://pathbound.ai/docs/getting-started/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://pathbound.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://app.pathbound.ai/login
coverage:
  checked: '2026-11-20'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://pathbound.ai/docs/api/overview
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-20'
description: Pathbound AI provides an AI‑first execution layer for customer operations, unifying data from CRM, email, support, and other tools into real‑time customer profiles. It offers REST and streaming APIs for contacts, companies, deals, events, and more, enabling AI agents like Claude and ChatGPT to act on full customer context. Pricing is usage‑based with starter and growth plans.
json_schemas:
- name: PostV1AggregateRequest
  property_count: 8
  slug: pathbound-ai-post-v1-aggregate-request
- name: PostV1CompaniesTagsBulkResponse
  property_count: 5
  slug: pathbound-ai-post-v1-companies-tags-bulk-response
- name: PostV1ContactsTagsBulkRequest
  property_count: 4
  slug: pathbound-ai-post-v1-contacts-tags-bulk-request
- name: PostV1ContactsTagsBulkResponse
  property_count: 5
  slug: pathbound-ai-post-v1-contacts-tags-bulk-response
- name: PostV1DealsResponse
  property_count: 5
  slug: pathbound-ai-post-v1-deals-response
- name: PostV1MeetingsQueryRequest
  property_count: 15
  slug: pathbound-ai-post-v1-meetings-query-request
jsonld:
- class_count: 42
  name: Pathbound Ai Context
  property_count: 61
  slug: pathbound-ai-context
layout: provider
modified: '2026-11-20'
name: Pathbound AI
nav: Providers
network: true
overview: 'Pathbound AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Identity Resolution, Customer Data Platform, AI Integration, and CRM Integration.


  The Pathbound AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pathbound AI''s developer surface includes authentication, signup flow, documentation, API reference, getting-started guide, pricing, support, and 20 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Pathbound AI API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: pathbound-ai-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    base: 34.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.02
  coverage:
    artifact_dirs: 20
    catalog_earned: 50.8
    catalog_earned_first_party: 0.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 44.2
    discoverability: 62.5
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.0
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
    score: 30.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Pathbound AI Authentication
  slug: pathbound-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Pathbound AI Domain Security
  slug: pathbound-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Pathbound AI Vulnerability Disclosure
  slug: pathbound-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Pathbound AI Trust Center
  slug: pathbound-ai-trust-center
  summary_line: GDPR
slug: pathbound-ai
tags:
- Identity Resolution
- Customer Data Platform
- AI Integration
- CRM Integration
website: https://pathbound.ai/
---
