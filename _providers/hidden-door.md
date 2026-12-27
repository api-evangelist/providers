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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/hidden-door/mcp/hidden-door-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hidden-door-mcp.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.hiddendoor.co/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.hiddendoor.co
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hiddendoor.co/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.hiddendoor.co/support
- group: company
  title: ''
  type: Blog
  url: https://www.hiddendoor.co/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hiddendoor.co/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hiddendoor.co/legal/privacy
- group: auth
  href: https://artifacts.apis.io/hidden-door/security/hidden-door-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hidden-door-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/hidden-door/terms/hidden-door-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hidden-door-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hidden-door/privacy/hidden-door-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hidden-door-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hidden-door/eligibility/hidden-door-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hidden-door-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/hidden-door/data-license/hidden-door-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hidden-door-data-license.yml
created: '2026-07-17'
description: 'Hidden Door is an interactive storytelling platform where roleplay meets fan fiction, letting players step into imaginative worlds and shape branching narratives through their choices. Players pick a pre-built world, add modifiers, create a character, and experience a unique story with a full cast of characters, where every playthrough differs. Creators can build playable worlds in as little as thirty minutes, then share, publish, and get paid when others play. The company was surfaced as a portfolio company of Homebrew and Northzone and added to the API Evangelist network. Hidden Door ships a consumer web experience and publishes no developer API, SDK, or developer portal at this time. Sector: AI / entertainment.'
image: https://www.hiddendoor.co/icons/icon-512x512.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.hiddendoor.co over HTTP.
  name: Hidden Door
  slug: hidden-door
modified: '2026-10-06'
name: Hidden Door
nav: Providers
network: true
overview: 'Hidden Door is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Storytelling, Interactive Fiction, and Roleplay.


  Hidden Door''s developer surface includes pricing, support, engineering blog, and 10 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 14.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.98
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 14.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hidden-door/hidden-door-2026-07-25T221144.png
security:
- kind: domain-security
  name: Hidden Door Domain Security
  slug: hidden-door-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hidden-door
tags:
- Company
- Artificial Intelligence
- Storytelling
- Interactive Fiction
- Roleplay
- Gaming
- Entertainment
- User Generated Content
website: https://www.hiddendoor.co
---
