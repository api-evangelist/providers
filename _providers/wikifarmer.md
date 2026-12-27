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
  url: https://wikifarmer.com/en
- group: operate
  title: ''
  type: Support
  url: https://help.wikifarmer.com/en/knowledge/buyers-faq
- group: agent
  href: https://artifacts.apis.io/wikifarmer/llms/wikifarmer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wikifarmer-llms.txt
- group: auth
  href: https://artifacts.apis.io/wikifarmer/security/wikifarmer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wikifarmer-domain-security.yml
created: '2026-07-17'
description: Wikifarmer is a global agricultural platform that connects producers with buyers through a B2B marketplace for agricultural products and educates farmers through expert-reviewed content. It provides practical agricultural knowledge, market access, and price insights for farmers, agribusinesses, traders, and food companies worldwide, with a multilingual educational library covering crop cultivation, livestock, sustainability, soil management, irrigation, pest control, and post-harvest handling, alongside a global marketplace connecting suppliers and buyers and a price-insights service for agricultural commodities.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wikifarmer.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.wikifarmer.com over HTTP.
  name: Wikifarmer MCP Server
  slug: wikifarmer
modified: '2026-07-21'
name: Wikifarmer
nav: Providers
network: true
overview: 'Wikifarmer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, AgTech, Marketplace, and Farming.


  Wikifarmer''s developer surface includes support and 3 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.59
      facet: regulatory
      mean: 18.4
      score: 1.1
      weight: 0.15
    base: 6.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.18
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 4.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wikifarmer/wikifarmer-2026-09-02T170742.png
security:
- kind: domain-security
  name: Wikifarmer Domain Security
  slug: wikifarmer-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wikifarmer
tags:
- Company
- Agriculture
- AgTech
- Marketplace
- Farming
- B2B
- Education
- Commodities
- Price Data
- Sustainability
website: https://wikifarmer.com/en
---
