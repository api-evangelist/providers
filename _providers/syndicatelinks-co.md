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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Affiliate infrastructure platform API as described in the API Reference documentation.
  name: Syndicate Links API
  slug: syndicate-links-api
artifact_total: 13
asyncapis:
- description: ''
  name: Syndicatelinks Co Webhooks
  slug: syndicatelinks-co-webhooks
common:
- group: other
  href: https://artifacts.apis.io/syndicatelinks-co/capabilities/syndicatelinks-co-capability-edges.yml
  title: Syndicate Links Business Capability Map
  type: CapabilityMap
  url: capabilities/syndicatelinks-co-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/syndicatelinks-co/plans/syndicatelinks-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/syndicatelinks-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/syndicatelinks-co/asyncapi/syndicatelinks-co-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/syndicatelinks-co-webhooks.yml
- group: design
  href: https://artifacts.apis.io/syndicatelinks-co/conventions/syndicatelinks-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/syndicatelinks-co-conventions.yml
- group: auth
  href: https://artifacts.apis.io/syndicatelinks-co/authentication/syndicatelinks-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/syndicatelinks-co-authentication.yml
- group: agent
  href: https://artifacts.apis.io/syndicatelinks-co/llms/syndicatelinks-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/syndicatelinks-co-llms.txt
- group: other
  href: https://artifacts.apis.io/syndicatelinks-co/a2a/syndicatelinks-co-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/syndicatelinks-co-a2a.yml
- group: agent
  href: https://artifacts.apis.io/syndicatelinks-co/well-known/syndicatelinks-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/syndicatelinks-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/syndicatelinks-co/hosts/syndicatelinks-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/syndicatelinks-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/syndicatelinks-co/vendors/syndicatelinks-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/syndicatelinks-co-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://syndicatelinks.co/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://syndicatelinks.co/docs/getting-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.syndicatelinks.co</code
- group: auth
  href: https://artifacts.apis.io/syndicatelinks-co/security/syndicatelinks-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/syndicatelinks-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://syndicatelinks.co/
- group: docs
  title: ''
  type: Documentation
  url: https://syndicatelinks.co/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://syndicatelinks.co/pricing
- group: company
  title: ''
  type: Blog
  url: https://syndicatelinks.co/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://syndicatelinks.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://syndicatelinks.co/privacy
coverage:
  checked: '2026-11-26'
  detail: Documentation is provided as HTML pages without any OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://syndicatelinks.co/docs/api-reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Syndicate Links provides an affiliate infrastructure platform enabling merchants, publishers, agencies, and AI agents to capture referrals, attribute commissions, and automate payouts via a RESTful API. The service offers multi‑rail payouts (Stripe, Bitcoin Lightning, USDC/USDT), real‑time analytics, fraud protection, and developer‑first tools, with a free tier for individuals and scalable pricing for enterprises. It aims to create transparent, verifiable receipt of value exchange in the agent economy.
image: https://syndicatelinks.co/og-image.png
json_schemas:
- name: PostAffiliateEventsClickRequest
  property_count: 6
  slug: syndicatelinks-co-post-affiliate-events-click-request
- name: PostAffiliateEventsClickResponse
  property_count: 8
  slug: syndicatelinks-co-post-affiliate-events-click-response
- name: PostAffiliateEventsConversionRequest
  property_count: 6
  slug: syndicatelinks-co-post-affiliate-events-conversion-request
- name: PostAffiliateEventsConversionResponse
  property_count: 11
  slug: syndicatelinks-co-post-affiliate-events-conversion-response
- name: PostMerchantProductsRequest
  property_count: 7
  slug: syndicatelinks-co-post-merchant-products-request
- name: PostV1TrackRequest
  property_count: 4
  slug: syndicatelinks-co-post-v1-track-request
jsonld:
- class_count: 21
  name: Syndicatelinks Co Context
  property_count: 49
  slug: syndicatelinks-co-context
layout: provider
modified: '2026-11-26'
name: Syndicate Links
nav: Providers
network: true
overview: 'Syndicate Links is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Affiliates, Payments, Agent Economy, and Commerce.


  The Syndicate Links catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Syndicate Links'' developer surface includes authentication, API reference, getting-started guide, documentation, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: Syndicate Links Plans Pricing
  plan_count: 3
  slug: syndicatelinks-co-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Syndicate Links API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: syndicatelinks-co-rules
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    base: 38.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.53
  coverage:
    artifact_dirs: 24
    catalog_earned: 54.5
    catalog_earned_first_party: 12.0
    catalog_gap: 60.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 38.0
    developer_ergonomics: 46.5
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 38.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Syndicate Links Authentication
  slug: syndicatelinks-co-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Syndicate Links Domain Security
  slug: syndicatelinks-co-domain-security
  summary_line: TLSv1.3 · DMARC
slug: syndicatelinks-co
tags:
- Affiliates
- Payments
- Agent Economy
- Commerce
website: https://syndicatelinks.co/
---
