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
  band: agent-aware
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.pallet.com/
- group: company
  title: ''
  type: Blog
  url: https://www.pallet.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.pallet.com/demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pallet.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pallet.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/pallet/security/pallet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pallet-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/pallet/terms/pallet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pallet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pallet/privacy/pallet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pallet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pallet/eligibility/pallet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pallet-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pallet/ai-preferences/pallet-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pallet-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pallet/data-license/pallet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pallet-data-license.yml
created: '2026-07-17'
description: 'Pallet builds an AI-powered logistics workforce: autonomous AI agents that automate supply chain operations for freight brokerages, freight forwarders, FTL and LTL carriers, warehouses, and shippers. Its agents handle end-to-end workflows from quoting through order entry, track-and-trace, billing, and customer service, integrating with existing TMS, WMS, email, and legacy applications. The Atlas product surfaces revenue opportunities across freight operations. Pallet is backed by Bain Capital Ventures and General Catalyst. No public developer API, SDK, or documentation surface was found during enrichment.'
image: https://cdn.sanity.io/images/1ua24syd/production/9e6b6371626a4ae6220937feaeea3ceca82a3a62-3600x1890.png?rect=0,5,3600,1881&w=1200&h=627&q=95&fit=crop&auto=format
layout: provider
mcp_servers:
- description: Remote MCP server at api.pallet.com over HTTP.
  name: Pallet MCP Server
  slug: pallet
modified: '2026-07-20'
name: Pallet
nav: Providers
network: true
overview: 'Pallet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Physical AI, Logistics, Supply Chain, and Freight.


  Pallet''s developer surface includes engineering blog, signup flow, and 9 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 14.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.39
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.7
    operational_transparency: 0.0
  previous_composite: 13.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pallet/pallet-2026-08-07T191322.png
security:
- kind: domain-security
  name: Pallet Domain Security
  slug: pallet-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: pallet
tags:
- Company
- Physical AI
- Logistics
- Supply Chain
- Freight
- Transportation
- Artificial Intelligence
- Automation
website: https://www.pallet.com/
---
