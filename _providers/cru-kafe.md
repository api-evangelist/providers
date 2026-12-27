---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Shopify-native Universal Commerce Protocol surface served on crukafe.com: a hosted MCP endpoint for agent-driven catalog search, cart, and buyer-approved checkout, backed by Shopify Customer Account O'
  name: CRU Kafe Agent Commerce (UCP)
  slug: cru-kafe-agent-commerce-ucp
artifact_total: 5
common:
- group: company
  title: ''
  type: Blog
  url: https://www.crukafe.com/blogs/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.crukafe.com/blogs/news.atom
- group: auth
  href: https://artifacts.apis.io/cru-kafe/security/cru-kafe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cru-kafe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://crukafe.com
- group: agent
  href: https://artifacts.apis.io/cru-kafe/llms/cru-kafe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cru-kafe-llms.txt
- group: agent
  href: https://artifacts.apis.io/cru-kafe/well-known/cru-kafe-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cru-kafe-well-known.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.crukafe.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.crukafe.com/policies/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/cru-kafe/terms/cru-kafe-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cru-kafe-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cru-kafe/privacy/cru-kafe-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cru-kafe-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cru-kafe/eligibility/cru-kafe-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cru-kafe-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cru-kafe/data-license/cru-kafe-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cru-kafe-data-license.yml
created: '2026-07-17'
description: 'CRU Kafe is a London-founded organic coffee brand selling Fairtrade, ethically sourced coffee - including award-winning Nespresso-compatible pods from 33p per pod, plus ground coffee and beans - direct to consumers through its Shopify storefront at crukafe.com. Backed by Seedcamp, the company was added to the API Evangelist network as a portfolio lead. CRU Kafe publishes no first-party developer API; its machine-readable surface is the Shopify / Universal Commerce Protocol (UCP) agent-commerce layer served on its own domain: a hosted UCP MCP endpoint for agent-driven catalog search and buyer-approved checkout, an llms.txt / agents.md for AI shopping assistants, and Shopify Customer Account OAuth 2.0 / OpenID Connect identity.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cru-kafe.png
layout: provider
mcp_servers:
- description: Hosted agent-commerce MCP server exposed natively by CRU Kafe's Shopify storefront via the Universal Commerce Protocol (UCP). Lets agents search the catalog, build a cart, and drive a buyer-approved c
  name: CRU Kafe Shopping (UCP)
  slug: cru-kafe-shopping-ucp
modified: '2026-10-06'
name: CRU Kafe
nav: Providers
network: true
overview: 'CRU Kafe is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Coffee, E-Commerce, Retail, and Consumer Goods.


  CRU Kafe''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 22
scopes:
- name: CRU Kafe Scopes
  scope_count: 4
  slug: cru-kafe-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 18.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.21
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 71.7
    operational_transparency: 0.0
  previous_composite: 20.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cru-kafe/cru-kafe-2026-08-07T163930.png
security:
- kind: authentication
  name: CRU Kafe Authentication
  slug: cru-kafe-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CRU Kafe Domain Security
  slug: cru-kafe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cru-kafe
tags:
- Company
- Coffee
- E-Commerce
- Retail
- Consumer Goods
- Food and Beverage
- Shopify
- Agentic Commerce
- Universal Commerce Protocol
website: http://crukafe.com
---
