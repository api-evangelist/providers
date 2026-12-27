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
    dynamic_client_registration: false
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
  score: 22.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://bounce.com/
- group: company
  title: ''
  type: Blog
  url: https://bounce.com/blog
- group: operate
  title: ''
  type: Support
  url: https://bounce.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bounce.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bounce.com/legal/privacy
- group: agent
  href: https://artifacts.apis.io/bounce/llms/bounce-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bounce-llms.txt
- group: auth
  href: https://artifacts.apis.io/bounce/security/bounce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bounce-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/bounce/terms/bounce-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bounce-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bounce/privacy/bounce-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bounce-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bounce/eligibility/bounce-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bounce-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bounce/ai-preferences/bounce-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bounce-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bounce/data-license/bounce-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bounce-data-license.yml
created: '2026-07-17'
description: 'Bounce operates the world''s largest luggage storage network, connecting travelers with more than 32,000 vetted partner locations across 4,000+ cities worldwide where they can securely drop off bags, luggage, and packages by the hour or day and explore hands-free. Founded by Cody Candee in 2018, the company runs a two-sided marketplace: travelers book storage in advance or on the spot through the Bounce web and mobile apps, while local shops, hotels, and businesses earn revenue as storage partners. Bounce also offers luggage-delivery between hotels, airports, and city locations, a hotel solutions program, and an affiliate program. It is backed by Andreessen Horowitz, General Catalyst, and Sapphire. This profile currently tracks the company''s public web surface; Bounce publishes an llms.txt but no public developer API.'
image: https://bounce.com/static/thumbnail.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.bounce.com over HTTP.
  name: Bounce MCP Server
  slug: bounce
modified: '2026-07-18'
name: Bounce
nav: Providers
network: true
overview: 'Bounce is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Luggage Storage, Travel, Marketplace, and Logistics.


  Bounce''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 13.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.13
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
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 13.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bounce/bounce-2026-07-25T203649.png
security:
- kind: domain-security
  name: Bounce Domain Security
  slug: bounce-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bounce
tags:
- Company
- Luggage Storage
- Travel
- Marketplace
- Logistics
- Consumer
- Storage Network
- Hospitality
website: https://bounce.com/
---
