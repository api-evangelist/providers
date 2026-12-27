---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    auth_clarity: served
    cli: half
    consent_identity: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 2
  name: InkSeal Agentic Access
  operation_count: 76
  slug: inkseal-net-agentic-access
  summary_line: 76 operations · 41 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://inkseal.net/api/v1
  baseurl_source: declared
  description: Workspace settings, the inbound mail inbox, the addresses it accepts documents from, and the account summary.
  name: InkSeal Account API
  slug: inkseal-net-account-api
- baseURL: https://inkseal.net/api/v1
  baseurl_source: declared
  description: 'Service credentials: minting, rotating, narrowing, and revoking API keys.'
  name: InkSeal Credentials API
  slug: inkseal-net-credentials-api
- baseURL: https://inkseal.net/api/v1
  baseurl_source: declared
  description: The workspace credit balance, its transaction history, and buying more.
  name: InkSeal Credits API
  slug: inkseal-net-credits-api
- baseURL: https://inkseal.net/api/v1
  baseurl_source: declared
  description: AI field detection runs over a normalized document, and their results.
  name: InkSeal Detection API
  slug: inkseal-net-detection-api
- baseURL: https://inkseal.net/api/v1
  baseurl_source: declared
  description: Uploading files, tracking normalization, and reading the normalized PDF and its page images.
  name: InkSeal Documents API
  slug: inkseal-net-documents-api
- baseURL: https://inkseal.net/api/v1
  baseurl_source: declared
  description: Draft envelopes, signers, fields, sending for signature, and the signing evidence.
  name: InkSeal Envelopes API
  slug: inkseal-net-envelopes-api
- baseURL: https://inkseal.net/api/v1
  baseurl_source: declared
  description: Envelopes the mail agent drafted from an inbound email, and their approval or cancellation.
  name: InkSeal Inbound Requests API
  slug: inkseal-net-inbound-requests-api
- baseURL: https://inkseal.net/api/v1
  baseurl_source: declared
  description: Publish a template for respondents to fill and confirm by email.
  name: InkSeal Public links API
  slug: inkseal-net-public-links-api
- baseURL: https://inkseal.net/api/v1
  baseurl_source: declared
  description: Reusable document layouts with named roles and fields.
  name: InkSeal Templates API
  slug: inkseal-net-templates-api
- baseURL: https://inkseal.net/api/v1
  baseurl_source: declared
  description: Webhook subscriptions, their delivery history, and manual retries.
  name: InkSeal Webhooks API
  slug: inkseal-net-webhooks-api
artifact_total: 28
asyncapis:
- description: ''
  name: Inkseal Net Webhooks
  slug: inkseal-net-webhooks
common:
- group: other
  href: https://artifacts.apis.io/inkseal-net/capabilities/inkseal-net-capability-edges.yml
  title: InkSeal Business Capability Map
  type: CapabilityMap
  url: capabilities/inkseal-net-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/inkseal-net/agentic-access/inkseal-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/inkseal-net-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/inkseal-net/plans/inkseal-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inkseal-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/inkseal-net/rules/inkseal-net-rules.yml
  title: ''
  type: Spectral
  url: rules/inkseal-net-rules.yml
- group: design
  href: https://artifacts.apis.io/inkseal-net/json-ld/inkseal-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/inkseal-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/inkseal-net/vocabulary/inkseal-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/inkseal-net-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/inkseal-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/inkseal-net/asyncapi/inkseal-net-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/inkseal-net-webhooks.yml
- group: design
  href: https://artifacts.apis.io/inkseal-net/data-model/inkseal-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/inkseal-net-data-model.yml
- group: build
  href: https://artifacts.apis.io/inkseal-net/cli/inkseal-net-cli.yml
  title: ''
  type: CLI
  url: cli/inkseal-net-cli.yml
- group: operate
  href: https://artifacts.apis.io/inkseal-net/changelog/inkseal-net-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/inkseal-net-changelog.yml
- group: design
  href: https://artifacts.apis.io/inkseal-net/conventions/inkseal-net-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/inkseal-net-conventions.yml
- group: design
  href: https://artifacts.apis.io/inkseal-net/conventions/inkseal-net-conventions.yml
  title: ''
  type: Conventions
  url: conventions/inkseal-net-conventions.yml
- group: auth
  href: https://artifacts.apis.io/inkseal-net/authentication/inkseal-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inkseal-net-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://inkseal.net/docs/api/versioning.md
- group: design
  href: https://artifacts.apis.io/inkseal-net/lifecycle/inkseal-net-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/inkseal-net-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/inkseal-net/errors/inkseal-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/inkseal-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/inkseal-net/conformance/inkseal-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inkseal-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inkseal-net/llms/inkseal-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inkseal-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/inkseal-net/well-known/inkseal-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inkseal-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/inkseal-net/hosts/inkseal-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inkseal-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/inkseal-net/vendors/inkseal-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inkseal-net-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://inkseal.net/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://inkseal.net/docs/changelog
- group: start
  title: ''
  type: SignUp
  url: https://inkseal.net/sign-up
- group: auth
  href: https://artifacts.apis.io/inkseal-net/security/inkseal-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inkseal-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inkseal.net/
- group: docs
  title: ''
  type: Documentation
  url: https://inkseal.net/docs
- group: docs
  title: ''
  type: APIReference
  url: https://inkseal.net/api/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://inkseal.net/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://inkseal.net/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inkseal.net/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inkseal.net/terms
created: '2026-11-12'
description: InkSeal provides a digital document signing platform that allows users to upload PDFs, Word files, or images and convert them into signable PDFs. Signers can review, sign, and return documents via a private link without needing an account. The service offers a credit‑based pricing model with no subscriptions, supporting individual and team workflows. Features include customizable signing fields, automatic reminders, audit trails, and integration options for developers through a RESTful API. InkSeal aims to simplify contract execution and document management for businesses of all sizes.
image: https://inkseal.net/opengraph-image-pwu6ef?c7af3eeb8c4cd993
json_schemas:
- name: AuditTrailEntry
  property_count: 9
  slug: inkseal-net-audit-trail-entry
- name: AuthorizedSender
  property_count: 10
  slug: inkseal-net-authorized-sender
- name: DetectionRun
  property_count: 22
  slug: inkseal-net-detection-run
- name: EnvelopeCreated
  property_count: 17
  slug: inkseal-net-envelope-created
- name: EnvelopeDetail
  property_count: 23
  slug: inkseal-net-envelope-detail
- name: StructuredEnvelopeField
  property_count: 16
  slug: inkseal-net-structured-envelope-field
jsonld:
- class_count: 120
  name: Inkseal Net Context
  property_count: 232
  slug: inkseal-net-context
layout: provider
modified: '2026-11-12'
name: InkSeal
nav: Providers
network: true
overview: 'InkSeal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Credentials API, Credits API, and 7 more. Tagged areas include E-Signature, Developer API, and Credit Pricing.


  The InkSeal catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  InkSeal''s developer surface includes CLI, changelog, authentication, signup flow, documentation, API reference, getting-started guide, and 26 more developer resources.'
plans:
- name: InkSeal Plans Pricing
  plan_count: 5
  slug: inkseal-net-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: InkSeal API Rules
  rule_count: 67
  severity_counts:
    error: 57
    hint: 0
    info: 4
    warn: 6
  slug: inkseal-net-rules
score:
  band: strong
  composite: 56.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.64
  coverage:
    artifact_dirs: 27
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 78.8
    developer_ergonomics: 59.9
    discoverability: 64.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.6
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/inkseal-net/inkseal-net-2026-12-08T220602.png
security:
- kind: authentication
  name: InkSeal Authentication
  slug: inkseal-net-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: InkSeal Domain Security
  slug: inkseal-net-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 5
skills:
- name: inkseal-net-approve-inbound-request
  slug: inkseal-net-approve-inbound-request
  url: https://artifacts.apis.io/inkseal-net/skills/inkseal-net-approve-inbound-request.md
- name: inkseal-net-create-webhook-subscription
  slug: inkseal-net-create-webhook-subscription
  url: https://artifacts.apis.io/inkseal-net/skills/inkseal-net-create-webhook-subscription.md
- name: inkseal-net-manage-authorized-senders
  slug: inkseal-net-manage-authorized-senders
  url: https://artifacts.apis.io/inkseal-net/skills/inkseal-net-manage-authorized-senders.md
- name: inkseal-net-send-envelope
  slug: inkseal-net-send-envelope
  url: https://artifacts.apis.io/inkseal-net/skills/inkseal-net-send-envelope.md
- name: inkseal-net-top-up-credits
  slug: inkseal-net-top-up-credits
  url: https://artifacts.apis.io/inkseal-net/skills/inkseal-net-top-up-credits.md
slug: inkseal-net
tags:
- E-Signature
- Developer API
- Credit Pricing
website: https://inkseal.net/
---
