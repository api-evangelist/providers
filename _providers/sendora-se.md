---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    error_semantics: derived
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 2
  name: Sendora Agentic Access
  operation_count: 61
  slug: sendora-se-agentic-access
  summary_line: 61 operations · 32 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.sendora.se
  baseurl_source: declared
  description: One message to many, sent as a broadcast.
  name: Sendora Broadcasts API
  slug: sendora-se-broadcasts-api
- baseURL: https://api.sendora.se
  baseurl_source: declared
  description: Sending domains and their two DNS records, under an account key.
  name: Sendora Domains API
  slug: sendora-se-domains-api
- baseURL: https://api.sendora.se
  baseurl_source: declared
  description: A person's data erased from every server of the account, under an account key.
  name: Sendora Erasures API
  slug: sendora-se-erasures-api
- baseURL: https://api.sendora.se
  baseurl_source: declared
  description: 'The mail the server has received: the messages, their raw form and their attachments.'
  name: Sendora Inbound API
  slug: sendora-se-inbound-api
- baseURL: https://api.sendora.se
  baseurl_source: declared
  description: A server's own keys under one of them, up to two live at once; an account key manages them under /v1/servers/{id}/tokens, and the account's own keys are created in the dashboard.
  name: Sendora Keys API
  slug: sendora-se-keys-api
- baseURL: https://api.sendora.se
  baseurl_source: declared
  description: The Message events API from Sendora — 0 operation(s) for message events.
  name: Sendora Message events API
  slug: sendora-se-message-events-api
- baseURL: https://api.sendora.se
  baseurl_source: declared
  description: The message log and each message’s timeline.
  name: Sendora Messages API
  slug: sendora-se-messages-api
- baseURL: https://api.sendora.se
  baseurl_source: declared
  description: Addresses the server never tracks.
  name: Sendora Not-tracked list API
  slug: sendora-se-not-tracked-list-api
- baseURL: https://api.sendora.se
  baseurl_source: declared
  description: The Received mail API from Sendora — 0 operation(s) for received mail.
  name: Sendora Received mail API
  slug: sendora-se-received-mail-api
- baseURL: https://api.sendora.se
  baseurl_source: declared
  description: Hand messages over for delivery.
  name: Sendora Sending API
  slug: sendora-se-sending-api
- baseURL: https://api.sendora.se
  baseurl_source: declared
  description: 'The account’s servers and each one’s keys, under an account key: a server is created with its first key and holds up to two. GET /v1/server takes a server key and reads that key’s own server.'
  name: Sendora Servers API
  slug: sendora-se-servers-api
- baseURL: https://api.sendora.se
  baseurl_source: declared
  description: 'The streams of the server: transactional, broadcast, and at most one inbound.'
  name: Sendora Streams API
  slug: sendora-se-streams-api
- baseURL: https://api.sendora.se
  baseurl_source: declared
  description: Addresses the server no longer sends to.
  name: Sendora Suppressions API
  slug: sendora-se-suppressions-api
- baseURL: https://api.sendora.se
  baseurl_source: declared
  description: The The monthly cap API from Sendora — 0 operation(s) for the monthly cap.
  name: Sendora The monthly cap API
  slug: sendora-se-the-monthly-cap-api
- baseURL: https://api.sendora.se
  baseurl_source: declared
  description: The hosts that tracked links and the open pixel use, each a subdomain of a sending domain, under an account key.
  name: Sendora Tracking domains API
  slug: sendora-se-tracking-domains-api
- baseURL: https://api.sendora.se
  baseurl_source: declared
  description: Where events are posted, signed with each of the webhook’s live secrets, and every delivery of them.
  name: Sendora Webhooks API
  slug: sendora-se-webhooks-api
artifact_total: 22
asyncapis:
- description: ''
  name: Sendora Se Webhooks
  slug: sendora-se-webhooks
common:
- group: other
  href: https://artifacts.apis.io/sendora-se/capabilities/sendora-se-capability-edges.yml
  title: Sendora Business Capability Map
  type: CapabilityMap
  url: capabilities/sendora-se-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sendora-se/agentic-access/sendora-se-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sendora-se-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sendora-se/plans/sendora-se-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sendora-se-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sendora-se/rules/sendora-se-rules.yml
  title: ''
  type: Spectral
  url: rules/sendora-se-rules.yml
- group: design
  href: https://artifacts.apis.io/sendora-se/vocabulary/sendora-se-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sendora-se-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sendora-se/asyncapi/sendora-se-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sendora-se-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/sendora-se/changelog/sendora-se-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sendora-se-changelog.yml
- group: design
  href: https://artifacts.apis.io/sendora-se/conventions/sendora-se-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sendora-se-conventions.yml
- group: design
  href: https://artifacts.apis.io/sendora-se/conventions/sendora-se-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sendora-se-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sendora-se/authentication/sendora-se-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sendora-se-authentication.yml
- group: design
  href: https://artifacts.apis.io/sendora-se/errors/sendora-se-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sendora-se-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sendora-se/conformance/sendora-se-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sendora-se-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sendora-se/llms/sendora-se-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sendora-se-llms.txt
- group: agent
  href: https://artifacts.apis.io/sendora-se/well-known/sendora-se-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sendora-se-well-known.yml
- group: other
  href: https://artifacts.apis.io/sendora-se/hosts/sendora-se-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sendora-se-hosts.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://sendora.se/docs/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.sendora.se`
- group: auth
  href: https://artifacts.apis.io/sendora-se/security/sendora-se-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sendora-se-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sendora.se/
- group: docs
  title: ''
  type: Documentation
  url: https://sendora.se/docs
- group: docs
  title: ''
  type: APIReference
  url: https://sendora.se/docs/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://sendora.se/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sendora.se/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sendora.se/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://sendora.se/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://sendora.se/contact
created: '2026-11-24'
description: Sendora AB provides a Swedish‑hosted transactional email service. It offers an API for sending emails, managing streams, broadcasts, webhooks, and SMTP submission. The platform includes a developer portal, documentation, pricing, and compliance pages such as terms, privacy, and data‑processing agreements. The service is operated in Sweden and targets developers needing reliable email delivery with SDKs for multiple languages.
image: https://sendora.se/og.png
layout: provider
modified: '2026-11-24'
name: Sendora
nav: Providers
network: true
overview: 'Sendora publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Broadcasts API, Domains API, Erasures API, and 13 more. Tagged areas include Email, Transactional, Sweden, and Software-as-a-Service.


  The Sendora catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Sendora''s developer surface includes changelog, authentication, documentation, API reference, pricing, getting-started guide, support, and 19 more developer resources.'
plans:
- name: Sendora Plans Pricing
  plan_count: 1
  slug: sendora-se-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Sendora API Rules
  rule_count: 51
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 7
  slug: sendora-se-rules
score:
  band: developing
  composite: 46.1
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
    base: 46.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.13
  coverage:
    artifact_dirs: 21
    catalog_earned: 45.8
    catalog_earned_first_party: 8.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 64.0
    developer_ergonomics: 48.8
    discoverability: 64.3
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 81.3
      total: 16
    mcp: derived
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
security:
- kind: authentication
  name: Sendora Authentication
  slug: sendora-se-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Sendora Domain Security
  slug: sendora-se-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sendora-se
tags:
- Email
- Transactional
- Sweden
- Software-as-a-Service
website: https://sendora.se/
---
