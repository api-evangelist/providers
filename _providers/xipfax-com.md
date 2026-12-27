---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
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
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: XipHub Inc Agentic Access
  operation_count: 14
  slug: xipfax-com-agentic-access
  summary_line: 14 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.xipfax.com
  baseurl_source: declared
  description: The Faxes API from XipHub Inc, for faxes.
  name: XipHub Inc Faxes API
  slug: xipfax-com-faxes-api
- baseURL: https://api.xipfax.com
  baseurl_source: declared
  description: The Offices API from XipHub Inc, for offices.
  name: XipHub Inc Offices API
  slug: xipfax-com-offices-api
- baseURL: https://api.xipfax.com
  baseurl_source: declared
  description: The Plan API from XipHub Inc, for plan.
  name: XipHub Inc Plan API
  slug: xipfax-com-plan-api
- baseURL: https://api.xipfax.com
  baseurl_source: declared
  description: The Quote API from XipHub Inc, for quote.
  name: XipHub Inc Quote API
  slug: xipfax-com-quote-api
- baseURL: https://api.xipfax.com
  baseurl_source: declared
  description: The Webhook endpoints API from XipHub Inc, for webhook endpoints.
  name: XipHub Inc Webhook endpoints API
  slug: xipfax-com-webhook-endpoints-api
- baseURL: https://api.xipfax.com
  baseurl_source: declared
  description: The Webhooks API from XipHub Inc, for webhooks.
  name: XipHub Inc Webhooks API
  slug: xipfax-com-webhooks-api
- baseURL: https://api.xipfax.com
  baseurl_source: declared
  description: The Draft API from XipHub Inc, for draft.
  name: XipHub Inc Draft API
  slug: xipfax-com-draft-api
artifact_total: 24
asyncapis:
- description: ''
  name: Xipfax Com Webhooks
  slug: xipfax-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/xipfax-com/capabilities/xipfax-com-capability-edges.yml
  title: XipHub Inc Business Capability Map
  type: CapabilityMap
  url: capabilities/xipfax-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/xipfax-com/agentic-access/xipfax-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xipfax-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/xipfax-com/plans/xipfax-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xipfax-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/xipfax-com/rules/xipfax-com-rules.yml
  title: ''
  type: Spectral
  url: rules/xipfax-com-rules.yml
- group: design
  href: https://artifacts.apis.io/xipfax-com/json-ld/xipfax-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/xipfax-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/xipfax-com/vocabulary/xipfax-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xipfax-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/xipfax-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/xipfax-com/asyncapi/xipfax-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/xipfax-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/xipfax-com/data-model/xipfax-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xipfax-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/xipfax-com/changelog/xipfax-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/xipfax-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/xipfax-com/conventions/xipfax-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/xipfax-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/xipfax-com/conventions/xipfax-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/xipfax-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/xipfax-com/authentication/xipfax-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xipfax-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/xipfax-com/lifecycle/xipfax-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/xipfax-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/xipfax-com/errors/xipfax-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xipfax-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/xipfax-com/conformance/xipfax-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xipfax-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/xipfax-com/hosts/xipfax-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xipfax-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/xipfax-com/vendors/xipfax-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xipfax-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/xipfax-com/packages/xipfax-com-packages.yml
  title: ''
  type: SDKs
  url: packages/xipfax-com-packages.yml
- group: build
  href: https://artifacts.apis.io/xipfax-com/packages/xipfax-com-packages.yml
  title: ''
  type: Packages
  url: packages/xipfax-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xipfax.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xipfax.com/legal/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://xipfax.com/pricing/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.xipfax.com/docs/guides/quickstart
- group: auth
  href: https://artifacts.apis.io/xipfax-com/scopes/xipfax-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/xipfax-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/xipfax-com/security/xipfax-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xipfax-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xipfax.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.xipfax.com/docs
created: '2026-11-29'
description: XipFax offers a modern, cloud‑based fax service that enables users to send faxes directly from smartphones, tablets, or computers without needing a physical fax machine. The platform provides pay‑per‑fax pricing, supports documents up to 10 pages per transmission, and includes real‑time delivery status notifications. It also features secure transmission, API access for developers, and integration with popular business workflows, making faxing simple, reliable, and scalable for individuals and enterprises alike.
json_schemas:
- name: DocumentAdded
  property_count: 2
  slug: xipfax-com-document-added
- name: DraftDocument
  property_count: 6
  slug: xipfax-com-draft-document
- name: Fax
  property_count: 16
  slug: xipfax-com-fax
- name: Quote
  property_count: 6
  slug: xipfax-com-quote
- name: SendDraft
  property_count: 3
  slug: xipfax-com-send-draft
- name: Sent
  property_count: 3
  slug: xipfax-com-sent
jsonld:
- class_count: 20
  name: Xipfax Com Context
  property_count: 55
  slug: xipfax-com-context
layout: provider
modified: '2026-11-29'
name: XipHub Inc
nav: Providers
network: true
overview: 'XipHub Inc publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Faxes API, Offices API, Plan API, and 4 more. Tagged areas include Fax, Online Fax, Document Delivery, IRS Fax Numbers, and AI Assistant.


  The XipHub Inc catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  XipHub Inc''s developer surface includes changelog, authentication, pricing, getting-started guide, documentation, and 23 more developer resources.'
plans:
- name: XipHub Inc Plans Pricing
  plan_count: 3
  slug: xipfax-com-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: XipHub Inc API Rules
  rule_count: 71
  severity_counts:
    error: 68
    hint: 0
    info: 1
    warn: 2
  slug: xipfax-com-rules
scopes:
- name: XipHub Inc Scopes
  scope_count: 2
  slug: xipfax-com-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: developing
  composite: 50.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 17.9
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.91
  coverage:
    artifact_dirs: 27
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 79.8
    developer_ergonomics: 41.3
    discoverability: 62.5
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 85.7
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: XipHub Inc Authentication
  slug: xipfax-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: XipHub Inc Domain Security
  slug: xipfax-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: xipfax-com-create-and-send-draft
  slug: xipfax-com-create-and-send-draft
  url: https://artifacts.apis.io/xipfax-com/skills/xipfax-com-create-and-send-draft.md
- name: xipfax-com-manage-webhook-endpoints
  slug: xipfax-com-manage-webhook-endpoints
  url: https://artifacts.apis.io/xipfax-com/skills/xipfax-com-manage-webhook-endpoints.md
- name: xipfax-com-quote-fax
  slug: xipfax-com-quote-fax
  url: https://artifacts.apis.io/xipfax-com/skills/xipfax-com-quote-fax.md
slug: xipfax-com
tags:
- Fax
- Online Fax
- Document Delivery
- IRS Fax Numbers
- AI Assistant
website: https://xipfax.com
---
