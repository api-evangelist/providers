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
    idempotency: derived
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
    pagination_ratio: false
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
  score: 38.4
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'Faivelo core API as documented publicly: 16 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: Faivelo core API
  slug: core-api
- description: 'Faivelo transactional API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: Faivelo transactional API
  slug: transactional-api
- description: 'Faivelo v1 API as documented publicly: 12 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: Faivelo v1 API
  slug: v1-api
artifact_total: 28
asyncapis:
- description: ''
  name: Faivelo Com Webhooks
  slug: faivelo-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/faivelo-com/capabilities/faivelo-com-capability-edges.yml
  title: Faivelo Business Capability Map
  type: CapabilityMap
  url: capabilities/faivelo-com-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/faivelo-com/rate-limits/faivelo-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/faivelo-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/faivelo-com/plans/faivelo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/faivelo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/faivelo-com/rules/faivelo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/faivelo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/faivelo-com/json-ld/faivelo-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/faivelo-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/faivelo-com/vocabulary/faivelo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/faivelo-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/faivelo-com/asyncapi/faivelo-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/faivelo-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/faivelo-com/data-model/faivelo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/faivelo-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/faivelo-com/conventions/faivelo-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/faivelo-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/faivelo-com/conventions/faivelo-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/faivelo-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/faivelo-com/authentication/faivelo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/faivelo-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/faivelo-com/conformance/faivelo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/faivelo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/faivelo-com/llms/faivelo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/faivelo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/faivelo-com/well-known/faivelo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/faivelo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/faivelo-com/hosts/faivelo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/faivelo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/faivelo-com/vendors/faivelo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/faivelo-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://faivelo.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://faivelo.com/terms
- group: operate
  title: ''
  type: Support
  url: https://faivelo.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://faivelo.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://faivelo.com/docs/billing/plans/
- group: start
  title: ''
  type: Login
  url: https://faivelo.com/login
- group: company
  title: ''
  type: Blog
  url: https://faivelo.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://faivelo.com/guides/cloudflare-email-setup
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.faivelo.com/
- group: docs
  title: ''
  type: APIReference
  url: https://faivelo.com/docs/api
- group: auth
  href: https://artifacts.apis.io/faivelo-com/security/faivelo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/faivelo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://faivelo.com/
coverage:
  checked: '2026-11-07'
  detail: GraphQL endpoint https://faivelo.com/api/graphql returns 401 Unauthorized, indicating API is auth‑required.
  evidence:
  - status: 401
    url: https://faivelo.com/api/graphql
  reason: auth-required
  state: gated
created: '2026-11-07'
description: Faivelo offers flat‑rate business email hosting with unlimited mailboxes, domain registration, and built‑in IMAP/SMTP, webmail, and two‑factor sign‑in. It provides a transactional and marketing email API, AI‑powered mail agents, and tools such as calendars, contacts, and meetings for teams, founders, sales groups, and small businesses. All plans include spam filtering, DKIM/SPF/DMARC setup, and migration from existing providers.
image: https://faivelo.com/og-image.png?v=2
json_schemas:
- name: GetApiV1EmailsIdResponse
  property_count: 1
  slug: faivelo-com-get-api-v1-emails-id-response
- name: GetEmailsIdResponse
  property_count: 2
  slug: faivelo-com-get-emails-id-response
- name: GetMailHostResponse
  property_count: 2
  slug: faivelo-com-get-mail-host-response
- name: GetServicesResponse
  property_count: 2
  slug: faivelo-com-get-services-response
- name: PostApiPartnerCustomersRequest
  property_count: 3
  slug: faivelo-com-post-api-partner-customers-request
- name: PostApiUserApiKeysResponse
  property_count: 2
  slug: faivelo-com-post-api-user-api-keys-response
- name: PostApiV1EmailsRequest
  property_count: 4
  slug: faivelo-com-post-api-v1-emails-request
- name: PostApiV1MailboxesAddressAttachmentsRequest
  property_count: 2
  slug: faivelo-com-post-api-v1-mailboxes-address-attachments-request
- name: PostApiV1MailboxesAddressAttachmentsResponse
  property_count: 2
  slug: faivelo-com-post-api-v1-mailboxes-address-attachments-response
- name: PostApiV1MailboxesAddressSendRequest
  property_count: 10
  slug: faivelo-com-post-api-v1-mailboxes-address-send-request
- name: PostApiV1MailboxesAddressSendResponse
  property_count: 1
  slug: faivelo-com-post-api-v1-mailboxes-address-send-response
- name: PostApiV1MailboxesMyAgentRequest
  property_count: 2
  slug: faivelo-com-post-api-v1-mailboxes-my-agent-request
- name: PostCustomersIdApiKeysRequest
  property_count: 2
  slug: faivelo-com-post-customers-id-api-keys-request
- name: PostCustomersIdDomainsDomainPlanRequest
  property_count: 1
  slug: faivelo-com-post-customers-id-domains-domain-plan-request
- name: PostCustomersIdPlanRequest
  property_count: 1
  slug: faivelo-com-post-customers-id-plan-request
- name: PostMailboxesAddressAttachmentsRequest
  property_count: 2
  slug: faivelo-com-post-mailboxes-address-attachments-request
- name: PostMailboxesAddressAttachmentsResponse
  property_count: 2
  slug: faivelo-com-post-mailboxes-address-attachments-response
- name: PostMailboxesAddressSendRequest
  property_count: 5
  slug: faivelo-com-post-mailboxes-address-send-request
jsonld:
- class_count: 33
  name: Faivelo Com Context
  property_count: 30
  slug: faivelo-com-context
layout: provider
modified: '2026-11-07'
name: Faivelo
nav: Providers
network: true
overview: 'Faivelo is listed with 3 APIs on the [APIs.io](https://apis.io/) network: core API, transactional API, and v1 API. Tagged areas include Business Email, Transactional Email, Marketing Email, Email API, and AI Agents.


  The Faivelo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Faivelo''s developer surface includes authentication, support, pricing, engineering blog, getting-started guide, documentation, API reference, and 21 more developer resources.'
plans:
- name: Faivelo Plans Pricing
  plan_count: 5
  slug: faivelo-com-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 7
  name: Faivelo Rate Limits
  slug: faivelo-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Faivelo API Rules
  rule_count: 42
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 3
  slug: faivelo-com-rules
score:
  band: developing
  composite: 45.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    base: 43.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.27
  coverage:
    artifact_dirs: 24
    catalog_earned: 84.8
    catalog_earned_first_party: 24.0
    catalog_gap: 30.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 32.9
    developer_ergonomics: 37.2
    discoverability: 69.6
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Faivelo Authentication
  slug: faivelo-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Faivelo Domain Security
  slug: faivelo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: faivelo-com
tags:
- Business Email
- Transactional Email
- Marketing Email
- Email API
- AI Agents
website: https://faivelo.com/
---
