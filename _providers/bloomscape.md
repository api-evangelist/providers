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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/bloomscape/security/bloomscape-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomscape-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bloomscape.com
- group: company
  title: ''
  type: Blog
  url: https://bloomscape.com/plant-life/
- group: operate
  title: ''
  type: Support
  url: https://support.bloomscape.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bloomscape.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bloomscape.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/bloomscape/terms/bloomscape-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomscape-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomscape/privacy/bloomscape-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bloomscape-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bloomscape/eligibility/bloomscape-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloomscape-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bloomscape/ai-preferences/bloomscape-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bloomscape-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bloomscape/data-license/bloomscape-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloomscape-data-license.yml
created: '2026-07-17'
description: Bloomscape is a direct-to-consumer houseplant company that grows plants in its own greenhouses and ships them fully grown directly to customers' doors, bypassing traditional retail and nursery supply chains. Alongside houseplants, it sells planters, plant-care accessories, and gifting options, and backs every order with its Grow-How team of horticultural experts plus a plant guarantee. The company was surfaced as a portfolio company of General Catalyst and added to the API Evangelist network. Bloomscape operates a consumer e-commerce storefront and publishes no public developer API, SDK, or documented developer surface at this time; this profile captures its public web, support, and legal properties along with a domain-security probe.
image: https://bloomscape.com/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.bloomscape.com over HTTP.
  name: Bloomscape MCP Server
  slug: bloomscape
modified: '2026-07-18'
name: Bloomscape
nav: Providers
network: true
overview: 'Bloomscape is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Houseplants, E-Commerce, and Direct to Consumer.


  Bloomscape''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.29
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.7
    operational_transparency: 0.0
  previous_composite: 12.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bloomscape/bloomscape-2026-07-25T203412.png
security:
- kind: domain-security
  name: Bloomscape Domain Security
  slug: bloomscape-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bloomscape
tags:
- Company
- Consumer
- Houseplants
- E-Commerce
- Direct to Consumer
- Gardening
- Retail
website: https://bloomscape.com
---
