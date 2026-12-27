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
  band: human-only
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Smart Home Explorer's product data and reviews, as documented in the Guides section.
  name: Smart Home Explorer API
  slug: smart-home-explorer-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/smarthomeexplorer-com/llms/smarthomeexplorer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smarthomeexplorer-com-llms.txt
- group: other
  href: https://artifacts.apis.io/smarthomeexplorer-com/hosts/smarthomeexplorer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smarthomeexplorer-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/smarthomeexplorer-com/vendors/smarthomeexplorer-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/smarthomeexplorer-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.smarthomeexplorer.com/news
- group: docs
  title: ''
  type: Documentation
  url: https://www.smarthomeexplorer.com/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://www.smarthomeexplorer.com/guides/best-smart-garage-complete-setup-2026
- group: auth
  href: https://artifacts.apis.io/smarthomeexplorer-com/security/smarthomeexplorer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smarthomeexplorer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smarthomeexplorer.com/
- group: company
  title: ''
  type: About
  url: https://www.smarthomeexplorer.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smarthomeexplorer.com/privacy-policy
coverage:
  checked: '2026-11-25'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://www.smarthomeexplorer.com/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-24'
description: Smart Home Explorer aggregates expert reviews from over 150 sources to provide consensus rankings for smart home devices. Since 2024, it offers buying guides, product scores, and methodology details, helping consumers make informed decisions across categories like lighting, climate, security, and cleaning. The site updates weekly, verifies prices, and discloses affiliate relationships, aiming for transparent, data‑driven recommendations.
image: https://www.smarthomeexplorer.com/opengraph-image?0bfada26f7262837
layout: provider
modified: '2026-11-24'
name: Smart Home Explorer
nav: Providers
network: true
overview: 'Smart Home Explorer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Smart Home, Reviews, Consumer Guides, IoT, and Affiliate Disclosure.


  Smart Home Explorer''s developer surface includes documentation, getting-started guide, and 8 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 12.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.27
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Smart Home Explorer Domain Security
  slug: smarthomeexplorer-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: smarthomeexplorer-com
tags:
- Smart Home
- Reviews
- Consumer Guides
- IoT
- Affiliate Disclosure
website: https://smarthomeexplorer.com/
---
