---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: MailValid Agentic Access
  operation_count: 9
  slug: mailvalid-io-agentic-access
  summary_line: 9 operations · 4 acting
api_count: 1
apis:
- baseURL: https://mailvalid.io
  baseurl_source: declared
  description: Check your credit balance and usage history.
  name: MailValid Credits API
  slug: mailvalid-io-credits-api
- baseURL: https://mailvalid.io
  baseurl_source: declared
  description: Verify single or bulk email addresses (syntax, DNS/MX, SMTP, disposable/role/catch-all detection).
  name: MailValid Verification API
  slug: mailvalid-io-verification-api
- baseURL: https://mailvalid.io
  baseurl_source: declared
  description: Submit bounce / delivery events.
  name: MailValid Webhooks API
  slug: mailvalid-io-webhooks-api
artifact_total: 18
asyncapis:
- description: ''
  name: Mailvalid Io Webhooks
  slug: mailvalid-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/mailvalid-io/agentic-access/mailvalid-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mailvalid-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/mailvalid-io/rate-limits/mailvalid-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mailvalid-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mailvalid-io/plans/mailvalid-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mailvalid-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mailvalid-io/rules/mailvalid-io-rules.yml
  title: ''
  type: Spectral
  url: rules/mailvalid-io-rules.yml
- group: design
  href: https://artifacts.apis.io/mailvalid-io/json-ld/mailvalid-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mailvalid-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/mailvalid-io/vocabulary/mailvalid-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mailvalid-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mailvalid-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mailvalid-io/asyncapi/mailvalid-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mailvalid-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mailvalid-io/data-model/mailvalid-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mailvalid-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/mailvalid-io/errors/mailvalid-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mailvalid-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mailvalid-io/conformance/mailvalid-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mailvalid-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mailvalid-io/llms/mailvalid-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mailvalid-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/mailvalid-io/well-known/mailvalid-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mailvalid-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mailvalid-io/hosts/mailvalid-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mailvalid-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/mailvalid-io/vendors/mailvalid-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mailvalid-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mailvalid.io/terms
- group: operate
  title: ''
  type: Support
  url: https://mailvalid.io/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mailvalid.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://mailvalid.io/pricing
- group: start
  title: ''
  type: Login
  url: https://mailvalid.io/login
- group: docs
  title: ''
  type: Documentation
  url: https://mailvalid.io/docs
- group: company
  title: ''
  type: Blog
  url: https://mailvalid.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://mailvalid.io/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://mailvalid.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/mailvalid-io/authentication/mailvalid-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mailvalid-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mailvalid-io/security/mailvalid-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailvalid-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mailvalid.io/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://mailvalid.io/.well-known/agent-skills/index.json
created: '2026-11-17'
description: MailValid provides real-time email verification and list cleaning services, helping businesses reduce bounce rates, protect sender reputation, and maintain accurate CRM data. Their platform offers API access, bulk CSV cleaning, and AI-powered tools for validating disposable, role‑based, and catch‑all addresses, with detailed reporting and compliance features.
image: https://mailvalid.io/static/img/og-image.png
json_schemas:
- name: BounceWebhookRequest
  property_count: 1
  slug: mailvalid-io-bounce-webhook-request
- name: BounceWebhookResponse
  property_count: 4
  slug: mailvalid-io-bounce-webhook-response
- name: BulkJobListResponse
  property_count: 5
  slug: mailvalid-io-bulk-job-list-response
- name: BulkJobStatus
  property_count: 15
  slug: mailvalid-io-bulk-job-status
- name: BulkVerifyRequest
  property_count: 4
  slug: mailvalid-io-bulk-verify-request
- name: BulkVerifyResponse
  property_count: 6
  slug: mailvalid-io-bulk-verify-response
jsonld:
- class_count: 16
  name: Mailvalid Io Context
  property_count: 64
  slug: mailvalid-io-context
layout: provider
modified: '2026-11-17'
name: MailValid
nav: Providers
network: true
overview: 'MailValid publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Credits API, Verification API, and Webhooks API. Tagged areas include Email Verification, Data Hygiene, API Service, Software-as-a-Service, and B2B.


  The MailValid catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  MailValid''s developer surface includes support, pricing, documentation, engineering blog, getting-started guide, API reference, authentication, and 21 more developer resources.'
plans:
- name: MailValid Plans Pricing
  plan_count: 4
  slug: mailvalid-io-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 5
  name: MailValid Rate Limits
  slug: mailvalid-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: MailValid API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: mailvalid-io-rules
score:
  band: strong
  composite: 56.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.17
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 74.0
    developer_ergonomics: 48.3
    discoverability: 83.9
    operational_transparency: 35.7
  previous_composite: 56.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mailvalid-io/mailvalid-io-2026-12-08T225821.png
security:
- kind: authentication
  name: MailValid Authentication
  slug: mailvalid-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: MailValid Domain Security
  slug: mailvalid-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: mailvalid-io-verify-bulk-emails
  slug: mailvalid-io-verify-bulk-emails
  url: https://artifacts.apis.io/mailvalid-io/skills/mailvalid-io-verify-bulk-emails.md
slug: mailvalid-io
tags:
- Email Verification
- Data Hygiene
- API Service
- Software-as-a-Service
- B2B
website: https://mailvalid.io/
---
