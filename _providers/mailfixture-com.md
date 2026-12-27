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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 2
  name: mailfixture Agentic Access
  operation_count: 37
  slug: mailfixture-com-agentic-access
  summary_line: 37 operations · 19 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.mailfixture.com
  baseurl_source: declared
  description: Custom receiving domains (TXT + MX verification) plus the shared utility domains.
  name: mailfixture Domains API
  slug: mailfixture-com-domains-api
- baseURL: https://api.mailfixture.com
  baseurl_source: declared
  description: 'Capture hooks (webhook capture): public ingest URLs that record every HTTP request sent to them, for asserting the app under test fired its webhooks. Receive-only — captures are never forwarded, repla'
  name: mailfixture Hooks API
  slug: mailfixture-com-hooks-api
- baseURL: https://api.mailfixture.com
  baseurl_source: declared
  description: Receiving addresses. Deleting an inbox drops its messages immediately.
  name: mailfixture Inboxes API
  slug: mailfixture-com-inboxes-api
- baseURL: https://api.mailfixture.com
  baseurl_source: declared
  description: API keys. Secrets are argon2id-hashed at rest and revealed once at creation.
  name: mailfixture Keys API
  slug: mailfixture-com-keys-api
- baseURL: https://api.mailfixture.com
  baseurl_source: declared
  description: 'Received email: long-poll lists, full detail, extraction views, attachment downloads, server-side link following.'
  name: mailfixture Messages API
  slug: mailfixture-com-messages-api
- baseURL: https://api.mailfixture.com
  baseurl_source: declared
  description: Dedicated US numbers for inbound SMS (paid plans only; receive-only).
  name: mailfixture Phone Numbers API
  slug: mailfixture-com-phone-numbers-api
- baseURL: https://api.mailfixture.com
  baseurl_source: declared
  description: Received texts — extraction shapes are byte-identical to email.
  name: mailfixture Sms API
  slug: mailfixture-com-sms-api
- baseURL: https://api.mailfixture.com
  baseurl_source: declared
  description: Signed HTTPS event delivery (paid plans). Endpoints receive every event type; payloads never contain message bodies.
  name: mailfixture Webhooks API
  slug: mailfixture-com-webhooks-api
artifact_total: 23
asyncapis:
- description: ''
  name: Mailfixture Com Webhooks
  slug: mailfixture-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/mailfixture-com/agentic-access/mailfixture-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mailfixture-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mailfixture-com/plans/mailfixture-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mailfixture-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mailfixture-com/rules/mailfixture-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mailfixture-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mailfixture-com/json-ld/mailfixture-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mailfixture-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/mailfixture-com/vocabulary/mailfixture-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mailfixture-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mailfixture-com/asyncapi/mailfixture-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mailfixture-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mailfixture-com/data-model/mailfixture-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mailfixture-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/mailfixture-com/changelog/mailfixture-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mailfixture-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/mailfixture-com/conventions/mailfixture-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mailfixture-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://mailfixture.com/security
- group: auth
  href: https://artifacts.apis.io/mailfixture-com/authentication/mailfixture-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mailfixture-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/mailfixture-com/errors/mailfixture-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mailfixture-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mailfixture-com/conformance/mailfixture-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mailfixture-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mailfixture-com/llms/mailfixture-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mailfixture-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/mailfixture-com/well-known/mailfixture-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mailfixture-com-security.txt
- group: auth
  href: https://artifacts.apis.io/mailfixture-com/well-known/mailfixture-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mailfixture-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/mailfixture-com/well-known/mailfixture-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mailfixture-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mailfixture-com/hosts/mailfixture-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mailfixture-com-hosts.yml
- group: design
  title: ''
  type: Webhooks
  url: https://mailfixture.com/app/webhooks
- group: operate
  title: ''
  type: StatusPage
  url: https://mailfixture.com/status
- group: auth
  title: ''
  type: Security
  url: https://mailfixture.com/security
- group: start
  title: ''
  type: Login
  url: https://mailfixture.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://mailfixture.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MailFixture
- group: auth
  href: https://artifacts.apis.io/mailfixture-com/security/mailfixture-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mailfixture-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mailfixture-com/security/mailfixture-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mailfixture-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mailfixture-com/security/mailfixture-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailfixture-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mailfixture.com/
- group: docs
  title: ''
  type: Documentation
  url: https://mailfixture.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://mailfixture.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mailfixture.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mailfixture.com/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://mailfixture.com/openapi.json
  - status: null
    url: https://api.mailfixture.com/openapi.json
  - status: 401
    url: https://mailfixture.com/mcp
  - status: 401
    url: https://api.mailfixture.com/mcp
  - status: 200
    url: https://mailfixture.com/
  reason: partner-login
  state: gated
created: '2026-11-17'
description: Mailfixture provides an API that creates real test inboxes for developers. With a single call you can generate a disposable email address, receive OTPs, verification links, and other messages, and retrieve them programmatically. This enables reliable end‑to‑end testing of email flows, authentication, and spam handling without relying on external services. The service also offers SMS inboxes and detailed parsing of email content, making it ideal for CI pipelines and automated test suites.
image: https://mailfixture.com/static/og.png
json_schemas:
- name: CreateInboxRequest
  property_count: 3
  slug: mailfixture-com-create-inbox-request
- name: Domain
  property_count: 8
  slug: mailfixture-com-domain
- name: HookRequestDetail
  property_count: 13
  slug: mailfixture-com-hook-request-detail
- name: Hook
  property_count: 6
  slug: mailfixture-com-hook
- name: MessageDetail
  property_count: 14
  slug: mailfixture-com-message-detail
- name: PhoneNumber
  property_count: 5
  slug: mailfixture-com-phone-number
jsonld:
- class_count: 52
  name: Mailfixture Com Context
  property_count: 107
  slug: mailfixture-com-context
layout: provider
modified: '2026-11-17'
name: mailfixture
nav: Providers
network: true
overview: 'mailfixture publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Domains API, Hooks API, Inboxes API, and 5 more. Tagged areas include Email, Testing, Developer Tools, and Automation.


  The mailfixture catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  mailfixture''s developer surface includes changelog, authentication, API reference, documentation, pricing, and 27 more developer resources.'
plans:
- name: mailfixture Plans Pricing
  plan_count: 4
  slug: mailfixture-com-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: mailfixture API Rules
  rule_count: 67
  severity_counts:
    error: 58
    hint: 0
    info: 3
    warn: 6
  slug: mailfixture-com-rules
score:
  band: strong
  composite: 60.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.49
  coverage:
    artifact_dirs: 24
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 76.8
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mailfixture-com/mailfixture-com-2026-12-08T225758.png
security:
- kind: authentication
  name: mailfixture Authentication
  slug: mailfixture-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: mailfixture Domain Security
  slug: mailfixture-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: mailfixture Vulnerability Disclosure
  slug: mailfixture-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: mailfixture Trust Center
  slug: mailfixture-com-trust-center
  summary_line: GDPR
slug: mailfixture-com
tags:
- Email
- Testing
- Developer Tools
- Automation
website: https://mailfixture.com/
---
