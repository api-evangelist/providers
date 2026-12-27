---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.inboxy.net
  baseurl_source: declared
  description: Caller identity.
  name: Inboxy Account API
  slug: inboxy-net-account-api
- baseURL: https://api.inboxy.net
  baseurl_source: declared
  description: Mint and retire @inboxy.net aliases.
  name: Inboxy Addresses API
  slug: inboxy-net-addresses-api
- baseURL: https://api.inboxy.net
  baseurl_source: declared
  description: Manage your own API keys.
  name: Inboxy API keys API
  slug: inboxy-net-api-keys-api
- baseURL: https://api.inboxy.net
  baseurl_source: declared
  description: Read items from your feeds.
  name: Inboxy Articles API
  slug: inboxy-net-articles-api
- baseURL: https://api.inboxy.net
  baseurl_source: declared
  description: Signed download URLs.
  name: Inboxy Attachments API
  slug: inboxy-net-attachments-api
- baseURL: https://api.inboxy.net
  baseurl_source: declared
  description: Stripe checkout, billing portal, and plan changes.
  name: Inboxy Billing API
  slug: inboxy-net-billing-api
- baseURL: https://api.inboxy.net
  baseurl_source: declared
  description: Verify a custom domain for a future sending feature (1 on free and standard, 10 on pro). Verification only — a verified domain cannot yet be used to send mail.
  name: Inboxy Domains API
  slug: inboxy-net-domains-api
- baseURL: https://api.inboxy.net
  baseurl_source: declared
  description: RSS / Atom feed subscriptions.
  name: Inboxy Feeds API
  slug: inboxy-net-feeds-api
- baseURL: https://api.inboxy.net
  baseurl_source: declared
  description: Compose and send from your aliases.
  name: Inboxy Mail API
  slug: inboxy-net-mail-api
- baseURL: https://api.inboxy.net
  baseurl_source: declared
  description: List, read, search, mark, delete.
  name: Inboxy Messages API
  slug: inboxy-net-messages-api
- baseURL: https://api.inboxy.net
  baseurl_source: declared
  description: Logged outbound queue — what you or your agent sent.
  name: Inboxy Outbox API
  slug: inboxy-net-outbox-api
- baseURL: https://api.inboxy.net
  baseurl_source: declared
  description: Health, discovery.
  name: Inboxy Service API
  slug: inboxy-net-service-api
- baseURL: https://api.inboxy.net
  baseurl_source: declared
  description: Outbound event notifications (paid plans).
  name: Inboxy Webhooks API
  slug: inboxy-net-webhooks-api
artifact_total: 17
asyncapis:
- description: ''
  name: Inboxy Net Webhooks
  slug: inboxy-net-webhooks
common:
- group: other
  href: https://artifacts.apis.io/inboxy-net/capabilities/inboxy-net-capability-edges.yml
  title: Inboxy Business Capability Map
  type: CapabilityMap
  url: capabilities/inboxy-net-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/inboxy-net/plans/inboxy-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inboxy-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/inboxy-net/asyncapi/inboxy-net-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/inboxy-net-webhooks.yml
- group: design
  href: https://artifacts.apis.io/inboxy-net/data-model/inboxy-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/inboxy-net-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://inboxy.net/help/report-vulnerability
- group: design
  href: https://artifacts.apis.io/inboxy-net/errors/inboxy-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/inboxy-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/inboxy-net/conformance/inboxy-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inboxy-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inboxy-net/llms/inboxy-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inboxy-net-llms.txt
- group: auth
  href: https://artifacts.apis.io/inboxy-net/well-known/inboxy-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/inboxy-net-security.txt
- group: auth
  href: https://artifacts.apis.io/inboxy-net/well-known/inboxy-net-mta-sts-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/inboxy-net-mta-sts-security.txt
- group: agent
  href: https://artifacts.apis.io/inboxy-net/well-known/inboxy-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inboxy-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/inboxy-net/hosts/inboxy-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inboxy-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/inboxy-net/vendors/inboxy-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inboxy-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inboxy.net/terms
- group: operate
  title: ''
  type: Support
  url: https://inboxy.net/help
- group: operate
  title: ''
  type: StatusPage
  url: https://status.inboxy.net/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inboxy.net/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://inboxy.net/pricing
- group: start
  title: ''
  type: Login
  url: https://inboxy.net/login
- group: docs
  title: ''
  type: Documentation
  url: https://inboxy.net/docs/skill
- group: start
  title: ''
  type: GettingStarted
  url: https://inboxy.net/help/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://inboxy.net/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/inboxy
- group: auth
  href: https://artifacts.apis.io/inboxy-net/security/inboxy-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/inboxy-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/inboxy-net/security/inboxy-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inboxy-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inboxy.net/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://inboxy.net/.well-known/agent-skills/index.json
created: '2026-11-12'
description: Inboxy provides AI-friendly email aliasing with a daily digest, allowing agents to receive and send mail via @inboxy.net addresses while keeping personal email private. It offers up to five aliases, a summary of incoming messages, and MCP server integration for AI agents, all hosted on EU-resident infrastructure with strong privacy guarantees. Public beta includes unlimited inbound, limited outbound, and browser extensions for easy use.
image: https://inboxy.net/og.png
layout: provider
modified: '2026-11-12'
name: Inboxy
nav: Providers
network: true
overview: 'Inboxy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Addresses API, API keys API, and 10 more. Tagged areas include Email Alias, Browser Extension, and Daily Digest.


  The Inboxy catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Inboxy''s developer surface includes support, pricing, documentation, getting-started guide, API reference, and 22 more developer resources.'
plans:
- name: Inboxy Plans Pricing
  plan_count: 3
  slug: inboxy-net-plans-pricing
random_paper: 37
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.95
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 61.4
    developer_ergonomics: 38.8
    discoverability: 75.0
    operational_transparency: 35.7
  previous_composite: 51.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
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
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/inboxy-net/inboxy-net-2026-12-08T220256.png
security:
- kind: domain-security
  name: Inboxy Domain Security
  slug: inboxy-net-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Inboxy Vulnerability Disclosure
  slug: inboxy-net-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: inboxy-net
tags:
- Email Alias
- Browser Extension
- Daily Digest
website: https://inboxy.net/
---
