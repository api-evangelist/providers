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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/flow-life/llms/flow-life-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flow-life-llms.txt
- group: other
  href: https://artifacts.apis.io/flow-life/hosts/flow-life-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flow-life-hosts.yml
- group: other
  href: https://artifacts.apis.io/flow-life/vendors/flow-life-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flow-life-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flow.life/en/terms-of-service?showmenu=1
- group: start
  title: ''
  type: SignUp
  url: https://flow.life/en/properties/miami-brickell/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flow.life/en/privacy-policy?showmenu=1
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/flow-life/security/flow-life-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flow-life-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flow.life/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://flow.life/
  - status: null
    url: https://forgeglobal.com/flow-life_stock/
  reason: no-developer-program
  state: none
created: '2026-12-01'
description: Flow is a community‑focused brand offering rentals, hotel stays, apparel, and immersive content. Rooted in Riyadh and Miami, it connects users with themselves, neighbors, and nature through curated spaces, practices, and experiences, emphasizing oneness and sustainable living.
image: https://flowhouse.imgix.net/cms/Flow_Logo_FADED_GRADIENT_2_efb45ccafb.png?w=600&auto=format
layout: provider
modified: '2026-12-01'
name: Flow
nav: Providers
network: true
overview: 'Flow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Community, Rentals, Hospitality, and Lifestyle.


  Flow''s developer surface includes signup flow and 8 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.04
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.0
  provenance: null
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
screenshot: https://apis.io/screenshots/flow-life/flow-life-2026-12-08T210027.png
security:
- kind: domain-security
  name: Flow Domain Security
  slug: flow-life-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flow-life
tags:
- Company
- Community
- Rentals
- Hospitality
- Lifestyle
website: https://flow.life/
---
