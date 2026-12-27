---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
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
  score: 42.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://customer-api.debitura.com
  baseurl_source: declared
  description: 'For creditors: upload invoices to collection and track cases, with contracts, divisions, coverage, payments, tasks, users and webhooks.'
  name: Debitura Customer API
  slug: debitura-customer-api
- baseURL: https://referral-api.debitura.com
  baseurl_source: declared
  description: 'For platforms embedding debt collection as a referral: refer and preview cases, manage referred clients, mint OAuth tokens, and report on referrals, with webhooks.'
  name: Debitura Referral Partner API
  slug: debitura-referral-partner-api
- baseURL: https://collectionpartner-api.debitura.com
  baseurl_source: declared
  description: 'For collection agencies operating cases on the Debitura platform: work managed cases, run ingestion jobs, and manage users and webhooks.'
  name: Debitura Collection Partner API
  slug: debitura-collection-partner-api
artifact_total: 9
collections:
- collection_type: open
  name: Debitura Collection Partner API
  slug: open-debitura-collection-partner-api
- collection_type: open
  name: Debitura Customer API
  slug: open-debitura-customer-api
- collection_type: open
  name: Debitura Referral Partner API
  slug: open-debitura-referral-partner-api
common:
- group: auth
  href: https://artifacts.apis.io/debitura/security/debitura-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/debitura-domain-security.yml
- group: commercial
  title: Debitura Pricing (No Cure, No Pay success fee)
  type: Pricing
  url: https://www.debitura.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://docs.debitura.com/
- group: company
  title: ''
  type: Blog
  url: https://www.debitura.com/blog
- group: other
  href: https://artifacts.apis.io/debitura/capabilities/debitura-capability-edges.yml
  title: Debitura Business Capability Map
  type: CapabilityMap
  url: capabilities/debitura-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://debitura.com
created: '2026-08-01'
description: 'Debitura is a B2B cross-border debt collection platform, API-first, with consumer claims taken on only as larger portfolios. Pricing is No Cure, No Pay: a success fee only when money is recovered, from 6% in Europe and 7.5% elsewhere. It publishes three separate public REST APIs, one per role in the network rather than one API with role-gated endpoints: the Customer API for creditors uploading invoices to collection and tracking cases, the Referral Partner API for platforms embedding collection as a referral and tracking revenue share, and the Collection Partner API for collection agencies operating cases on the platform. All three are OpenAPI 3.0.4, each on its own host, and each authenticates with an API key in the XApiKey header; the Customer API additionally accepts a bearer token, and the Referral Partner API exposes OAuth operations for minting them. Webhooks appear in all three, each with a paired test surface for exercising events before going live. Debitura publishes
  its own APIs.json at docs.debitura.com, which is how this profile was built.'
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.debitura.com over HTTP; 16 tools listed.
  name: Debitura MCP Server
  slug: debitura
modified: '2026-10-06'
name: Debitura
nav: Providers
network: true
overview: 'Debitura publishes 3 API contracts indexed on the [APIs.io](https://apis.io/) network: Customer API, Referral Partner API, and Collection Partner API. Tagged areas include Debt Collection, Accounts Receivable, Debt Recovery, Fintech, and Payments.


  The Debitura catalog on APIs.io includes 1 Spectral governance ruleset.


  Debitura''s developer surface includes pricing, documentation, engineering blog, and 3 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Debitura API Rules
  rule_count: 65
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 17
  slug: debitura-rules
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 19.5
      score: 2.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 29.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.14
  coverage:
    artifact_dirs: 12
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 13.6
    contract_quality: 61.5
    developer_ergonomics: 11.6
    discoverability: 83.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.1
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 66.7
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/debitura/debitura-2026-08-07T164217.png
security:
- kind: domain-security
  name: Debitura Domain Security
  slug: debitura-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: debitura
tags:
- Debt Collection
- Accounts Receivable
- Debt Recovery
- Fintech
- Payments
- Invoicing
- Webhook
website: https://debitura.com
---
