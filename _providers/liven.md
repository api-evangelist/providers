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
    agentic_commerce: platform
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
    markdown_negotiation: true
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Liven provides a loyalty and payments platform; documentation is hosted at the help site.
  name: Liven API
  slug: liven-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/liven/vendors/liven-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/liven-vendors.yml
- group: agent
  href: https://artifacts.apis.io/liven/llms/liven-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liven-llms.txt
- group: auth
  href: https://artifacts.apis.io/liven/well-known/liven-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/liven-help-security.txt
- group: agent
  href: https://artifacts.apis.io/liven/well-known/liven-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/liven-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://liven.love/terms
- group: operate
  title: ''
  type: Support
  url: https://help.liven.love/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://liven.love/privacy
- group: company
  title: ''
  type: Blog
  url: https://liven.love/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.liven.love/
- group: other
  href: https://artifacts.apis.io/liven/hosts/liven-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/liven-hosts.yml
- group: auth
  href: https://artifacts.apis.io/liven/security/liven-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liven-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://liven.love
coverage:
  checked: '2026-12-19'
  detail: No owned OpenAPI/GraphQL spec was found; the only GraphQL endpoint appears to belong to a Shopify storefront, not Liven's API
  evidence:
  - status: 200
    url: https://shop.liven.love/api/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: 'Liven is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://framerusercontent.com/assets/Zxl10lDS015jL0LoJ4DHGQN3hs.jpg
layout: provider
modified: '2026-12-06'
name: Liven
nav: Providers
network: true
overview: 'Liven is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include dining wallet and Venue Marketplace.


  Liven''s developer surface includes support, engineering blog, documentation, and 9 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 19.5
      score: 13.9
      weight: 0.15
    base: 13.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.77
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/liven/liven-2026-12-08T225001.png
security:
- kind: domain-security
  name: Liven Domain Security
  slug: liven-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: liven
tags:
- dining wallet
- Venue Marketplace
website: https://liven.love
---
