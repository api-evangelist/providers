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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 44.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 3
  name: Formify Agentic Access
  operation_count: 56
  slug: formify-eu-agentic-access
  summary_line: 56 operations · 31 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://docs-api.formify.eu/v1
  baseurl_source: declared
  description: Account info and operations
  name: Formify Account API
  slug: formify-eu-account-api
- baseURL: https://docs-api.formify.eu/v1
  baseurl_source: declared
  description: '## API Key Token Exchange OAuth 2.0 with PKCE is the recommended authentication method for Formify API integrations because users authorize access in Formify and clients do not need to store long-live'
  name: Formify Auth API
  slug: formify-eu-auth-api
- baseURL: https://docs-api.formify.eu/v1
  baseurl_source: declared
  description: Handle and create document signature requests
  name: Formify Docs API
  slug: formify-eu-docs-api
- baseURL: https://docs-api.formify.eu/v1
  baseurl_source: declared
  description: Drafts allow you to save a document as a work-in-progress before sending it for signing. A draft stores all document settings (name, signees, signature placements, AI assistant, etc.) without actually
  name: Formify Drafts API
  slug: formify-eu-drafts-api
- baseURL: https://docs-api.formify.eu/v1
  baseurl_source: declared
  description: Upload files to use for signature requests
  name: Formify Files API
  slug: formify-eu-files-api
- baseURL: https://docs-api.formify.eu/v1
  baseurl_source: declared
  description: A **public link** is one reusable signing link that anyone who has it can open and sign. Every opener gets their own copy of the document, so one link can produce any number of finished documents. Thi
  name: Formify Links API
  slug: formify-eu-links-api
- baseURL: https://docs-api.formify.eu/v1
  baseurl_source: declared
  description: '## OAuth 2.0 Authorization Code Grant Flow Formify uses OAuth 2.0 to allow third-party applications to access the API on behalf of users. This section provides a step-by-step guide to implementing the'
  name: Formify OAuth API
  slug: formify-eu-oauth-api
- baseURL: https://docs-api.formify.eu/v1
  baseurl_source: declared
  description: A template is a reusable document with its signature fields already positioned, so creating a document from it only has to supply the recipients. **A template's `signeeDetails` describes roles, not pe
  name: Formify Templates API
  slug: formify-eu-templates-api
- baseURL: https://docs-api.formify.eu/v1
  baseurl_source: declared
  description: User info and operations
  name: Formify User API
  slug: formify-eu-user-api
- baseURL: https://docs-api.formify.eu/v1
  baseurl_source: declared
  description: Webhooks operations
  name: Formify Webhooks API
  slug: formify-eu-webhooks-api
artifact_total: 27
asyncapis:
- description: ''
  name: Formify Eu Webhooks
  slug: formify-eu-webhooks
common:
- group: other
  href: https://artifacts.apis.io/formify-eu/capabilities/formify-eu-capability-edges.yml
  title: Formify Business Capability Map
  type: CapabilityMap
  url: capabilities/formify-eu-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/formify-eu/agentic-access/formify-eu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/formify-eu-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/formify-eu/plans/formify-eu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/formify-eu-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/formify-eu/rules/formify-eu-rules.yml
  title: ''
  type: Spectral
  url: rules/formify-eu-rules.yml
- group: design
  href: https://artifacts.apis.io/formify-eu/json-ld/formify-eu-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/formify-eu-context.jsonld
- group: design
  href: https://artifacts.apis.io/formify-eu/vocabulary/formify-eu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/formify-eu-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/formify-eu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/formify-eu/asyncapi/formify-eu-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/formify-eu-webhooks.yml
- group: design
  href: https://artifacts.apis.io/formify-eu/data-model/formify-eu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/formify-eu-data-model.yml
- group: operate
  href: https://artifacts.apis.io/formify-eu/changelog/formify-eu-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/formify-eu-changelog.yml
- group: auth
  href: https://artifacts.apis.io/formify-eu/authentication/formify-eu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/formify-eu-authentication.yml
- group: design
  href: https://artifacts.apis.io/formify-eu/errors/formify-eu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/formify-eu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/formify-eu/conformance/formify-eu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/formify-eu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/formify-eu/llms/formify-eu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/formify-eu-llms.txt
- group: agent
  href: https://artifacts.apis.io/formify-eu/well-known/formify-eu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/formify-eu-well-known.yml
- group: other
  href: https://artifacts.apis.io/formify-eu/hosts/formify-eu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/formify-eu-hosts.yml
- group: other
  href: https://artifacts.apis.io/formify-eu/vendors/formify-eu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/formify-eu-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://formify.eu/privacy/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://formify.eu/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.formify.eu/changelog/
- group: company
  title: ''
  type: Blog
  url: https://formify.eu/blog
- group: docs
  title: ''
  type: APIReference
  url: https://developers.formify.eu/
- group: auth
  href: https://artifacts.apis.io/formify-eu/scopes/formify-eu-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/formify-eu-scopes.yml
- group: auth
  href: https://artifacts.apis.io/formify-eu/security/formify-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formify-eu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://formify.eu/
created: '2026-11-08'
description: Formify is an AI‑assisted e‑signing platform that helps businesses reduce language barriers and streamline contract workflows. It offers specialized AI assistants, multilingual support, contextual guidance, biometric verification, and compliance with GDPR and eIDAS, targeting SaaS, real‑estate and international enterprises.
image: https://cdn.prod.website-files.com/660bfb2f82e549c13f7d5d09/66d920a7271220d0fe169bc0_img-formify-opengraph.png
json_schemas:
- name: AccountCapabilities
  property_count: 23
  slug: formify-eu-account-capabilities
- name: ApiKeyTokenResponse
  property_count: 4
  slug: formify-eu-api-key-token-response
- name: CreateDraftRequest
  property_count: 11
  slug: formify-eu-create-draft-request
- name: FormField
  property_count: 14
  slug: formify-eu-form-field
- name: SignatureField
  property_count: 10
  slug: formify-eu-signature-field
- name: TemplateSignatureField
  property_count: 8
  slug: formify-eu-template-signature-field
- name: UpdateDraftRequest
  property_count: 10
  slug: formify-eu-update-draft-request
jsonld:
- class_count: 36
  name: Formify Eu Context
  property_count: 90
  slug: formify-eu-context
layout: provider
modified: '2026-11-08'
name: Formify
nav: Providers
network: true
overview: 'Formify publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Auth API, Docs API, and 7 more. Tagged areas include Company, Artificial Intelligence, E-signing, Legal Tech, and Multilingual.


  The Formify catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Formify''s developer surface includes changelog, authentication, pricing, engineering blog, API reference, and 20 more developer resources.'
plans:
- name: Formify Plans Pricing
  plan_count: 4
  slug: formify-eu-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Formify API Rules
  rule_count: 69
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 17
  slug: formify-eu-rules
scopes:
- name: Formify Scopes
  scope_count: 2
  slug: formify-eu-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: developing
  composite: 46.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.31
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 79.1
    developer_ergonomics: 22.7
    discoverability: 73.2
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.3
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
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/formify-eu/formify-eu-2026-12-08T210515.png
security:
- kind: authentication
  name: Formify Authentication
  slug: formify-eu-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Formify Domain Security
  slug: formify-eu-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: formify-eu-create-document-and-send-reminders
  slug: formify-eu-create-document-and-send-reminders
  url: https://artifacts.apis.io/formify-eu/skills/formify-eu-create-document-and-send-reminders.md
- name: formify-eu-webhook-create-and-retrieve
  slug: formify-eu-webhook-create-and-retrieve
  url: https://artifacts.apis.io/formify-eu/skills/formify-eu-webhook-create-and-retrieve.md
slug: formify-eu
tags:
- Company
- Artificial Intelligence
- E-signing
- Legal Tech
- Multilingual
website: https://formify.eu/
---
