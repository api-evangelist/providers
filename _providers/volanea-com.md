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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 73
  human_in_the_loop: 1
  name: Volanea Agentic Access
  operation_count: 135
  slug: volanea-com-agentic-access
  summary_line: 135 operations · 73 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.volanea.com
  baseurl_source: declared
  description: Usage, monthly caps, reputation, and invoices.
  name: Volanea Billing API
  slug: volanea-com-billing-api
- baseURL: https://api.volanea.com
  baseurl_source: declared
  description: One-off broadcasts with scheduling, A/B subjects, and engagement stats.
  name: Volanea Campaigns API
  slug: volanea-com-campaigns-api
- baseURL: https://api.volanea.com
  baseurl_source: declared
  description: 'The contact graph: CRUD, timeline, bulk operations, CSV import/export.'
  name: Volanea Contacts API
  slug: volanea-com-contacts-api
- baseURL: https://api.volanea.com
  baseurl_source: declared
  description: Sending domains, DNS records, and verification.
  name: Volanea Domains API
  slug: volanea-com-domains-api
- baseURL: https://api.volanea.com
  baseurl_source: declared
  description: The send log — every message across all sources.
  name: Volanea Emails API
  slug: volanea-com-emails-api
- baseURL: https://api.volanea.com
  baseurl_source: declared
  description: Product event ingestion (public key) and the event log.
  name: Volanea Events API
  slug: volanea-com-events-api
- baseURL: https://api.volanea.com
  baseurl_source: declared
  description: Inbound mail ingestion (used by the SMTP relay).
  name: Volanea Inbound API
  slug: volanea-com-inbound-api
- baseURL: https://api.volanea.com
  baseurl_source: declared
  description: 'Email inboxes for AI agents (private beta): real addresses that receive mail into threads, and reply from them. Received mail fires `email.received` with `inboxId`, `threadId`, the RFC `messageId`/`in'
  name: Volanea Inboxes API
  slug: volanea-com-inboxes-api
- baseURL: https://api.volanea.com
  baseurl_source: declared
  description: The Internal API from Volanea, for internal.
  name: Volanea Internal API
  slug: volanea-com-internal-api
- baseURL: https://api.volanea.com
  baseurl_source: declared
  description: API metadata.
  name: Volanea Meta API
  slug: volanea-com-meta-api
- baseURL: https://api.volanea.com
  baseurl_source: declared
  description: Dynamic (condition-driven) and static audiences.
  name: Volanea Segments API
  slug: volanea-com-segments-api
- baseURL: https://api.volanea.com
  baseurl_source: declared
  description: Transactional sending, with batching, scheduling, and idempotency.
  name: Volanea Send API
  slug: volanea-com-send-api
- baseURL: https://api.volanea.com
  baseurl_source: declared
  description: 'Engagement aggregates: the project rollup and the per-workflow funnel.'
  name: Volanea Stats API
  slug: volanea-com-stats-api
- baseURL: https://api.volanea.com
  baseurl_source: declared
  description: 'The do-not-send list: bounces, complaints, unsubscribes, and manual blocks.'
  name: Volanea Suppressions API
  slug: volanea-com-suppressions-api
- baseURL: https://api.volanea.com
  baseurl_source: declared
  description: Reusable content with versioning, rollback, and test sends.
  name: Volanea Templates API
  slug: volanea-com-templates-api
- baseURL: https://api.volanea.com
  baseurl_source: declared
  description: Email address validation.
  name: Volanea Verify API
  slug: volanea-com-verify-api
- baseURL: https://api.volanea.com
  baseurl_source: declared
  description: Signed event deliveries to your endpoints, with retries and replay.
  name: Volanea Webhooks API
  slug: volanea-com-webhooks-api
- baseURL: https://api.volanea.com
  baseurl_source: declared
  description: Event-triggered automation graphs and their executions.
  name: Volanea Workflows API
  slug: volanea-com-workflows-api
artifact_total: 32
common:
- group: other
  href: https://artifacts.apis.io/volanea-com/capabilities/volanea-com-capability-edges.yml
  title: Volanea Business Capability Map
  type: CapabilityMap
  url: capabilities/volanea-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/volanea-com/agentic-access/volanea-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/volanea-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/volanea-com/rules/volanea-com-rules.yml
  title: ''
  type: Spectral
  url: rules/volanea-com-rules.yml
- group: design
  href: https://artifacts.apis.io/volanea-com/json-ld/volanea-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/volanea-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/volanea-com/vocabulary/volanea-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/volanea-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/volanea-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/volanea-com/data-model/volanea-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/volanea-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/volanea-com/conventions/volanea-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/volanea-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/volanea-com/conventions/volanea-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/volanea-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/volanea-com/errors/volanea-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/volanea-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/volanea-com/conformance/volanea-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/volanea-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/volanea-com/llms/volanea-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/volanea-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/volanea-com/well-known/volanea-com-volanea-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/volanea-com-volanea-security.txt
- group: auth
  href: https://artifacts.apis.io/volanea-com/well-known/volanea-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/volanea-com-security.txt
- group: agent
  href: https://artifacts.apis.io/volanea-com/well-known/volanea-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/volanea-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/volanea-com/hosts/volanea-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/volanea-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/volanea-com/vendors/volanea-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/volanea-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.volanea.com/blog/tag/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.volanea.com/legal/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://www.volanea.com/status
- group: auth
  title: ''
  type: Security
  url: https://www.volanea.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.volanea.com/legal/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.volanea.com</code
- group: auth
  href: https://artifacts.apis.io/volanea-com/authentication/volanea-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/volanea-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/volanea-com/security/volanea-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/volanea-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/volanea-com/security/volanea-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/volanea-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/volanea-com/security/volanea-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/volanea-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://volanea.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.volanea.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.volanea.com/docs/api-reference
- group: commercial
  title: ''
  type: Pricing
  url: https://www.volanea.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.volanea.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.volanea.com/docs/api-reference
created: '2026-11-28'
description: Volanea provides a transactional email and campaign service built on Amazon SES, offering a unified API for sending emails, managing contacts, and automating workflows. Developers can integrate email sending, track deliveries, opens, clicks, and handle webhooks with HMAC signatures. The platform includes tools for DKIM/SPF verification, email verification, and migration guides from other email services.
image: https://www.volanea.com/og-image-v2.jpg
json_schemas:
- name: Billing
  property_count: 17
  slug: volanea-com-billing
- name: Campaign
  property_count: 28
  slug: volanea-com-campaign
- name: Domain
  property_count: 18
  slug: volanea-com-domain
- name: InboxMessage
  property_count: 29
  slug: volanea-com-inbox-message
- name: Inbox
  property_count: 13
  slug: volanea-com-inbox
- name: SendMessage
  property_count: 14
  slug: volanea-com-send-message
jsonld:
- class_count: 35
  name: Volanea Com Context
  property_count: 185
  slug: volanea-com-context
layout: provider
modified: '2026-11-28'
name: Volanea
nav: Providers
network: true
overview: 'Volanea publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Billing API, Campaigns API, Contacts API, and 15 more. Tagged areas include Email, Transactional, Software-as-a-Service, and AmazonSES.


  The Volanea catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Volanea''s developer surface includes authentication, documentation, API reference, pricing, engineering blog, getting-started guide, and 27 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Volanea API Rules
  rule_count: 59
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 15
  slug: volanea-com-rules
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 47.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.11
  coverage:
    artifact_dirs: 24
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 65.2
    developer_ergonomics: 52.8
    discoverability: 75.0
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: unknown
    skills: unknown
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
    applies: true
    score: 33.3
security:
- kind: authentication
  name: Volanea Authentication
  slug: volanea-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Volanea Domain Security
  slug: volanea-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Volanea Vulnerability Disclosure
  slug: volanea-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Volanea Trust Center
  slug: volanea-com-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: get-contact
  slug: volanea-com-get-contact
  url: https://artifacts.apis.io/volanea-com/skills/volanea-com-get-contact.md
slug: volanea-com
tags:
- Email
- Transactional
- Software-as-a-Service
- AmazonSES
website: https://volanea.com/
---
