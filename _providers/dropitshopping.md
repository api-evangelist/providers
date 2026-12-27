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
- description: API documented on the developer portal but no machine‑readable contract could be retrieved.
  name: Dropitshopping API
  slug: dropitshopping-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/dropitshopping/llms/dropitshopping-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dropitshopping-llms.txt
- group: auth
  href: https://artifacts.apis.io/dropitshopping/well-known/dropitshopping-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dropitshopping-help-security.txt
- group: agent
  href: https://artifacts.apis.io/dropitshopping/well-known/dropitshopping-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dropitshopping-well-known.yml
- group: other
  href: https://artifacts.apis.io/dropitshopping/hosts/dropitshopping-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dropitshopping-hosts.yml
- group: other
  href: https://artifacts.apis.io/dropitshopping/vendors/dropitshopping-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dropitshopping-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.dropit.shop/en/collections/14910149-getting-started
- group: auth
  href: https://artifacts.apis.io/dropitshopping/security/dropitshopping-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dropitshopping-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dropit.shop
- group: docs
  title: ''
  type: Documentation
  url: https://www.dropit.shop/about-us
- group: operate
  title: ''
  type: Support
  url: https://www.dropit.shop/contact
- group: company
  title: ''
  type: Blog
  url: https://www.dropit.shop/resources/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dropit.shop/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dropit.shop/legal/privacy
coverage:
  checked: '2026-11-30'
  detail: Developer portal pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://www.dropit.shop
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-30'
description: Dropit is an AI‑powered decision‑intelligence platform helping retailers optimise inventory, allocation and logistics. Founded in London, it offers a suite of tools for retail brands, malls and shopping centres, enabling smarter micro‑decisions for macro impact. The company provides hands‑free shopping, marketplace integration and analytics to improve operational efficiency and profitability.
image: https://cdn.prod.website-files.com/632aa948dbe986a2d707ced2/6748747e8ab09a510c9fea54_dropit_social.png
layout: provider
modified: '2026-11-30'
name: Dropitshopping
nav: Providers
network: true
overview: 'Dropitshopping is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Retail, Artificial Intelligence, Decision Intelligence, Inventory, and Logistics.


  Dropitshopping''s developer surface includes getting-started guide, documentation, support, engineering blog, and 9 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 17.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.42
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dropitshopping Domain Security
  slug: dropitshopping-domain-security
  summary_line: TLSv1.3 · HSTS
slug: dropitshopping
tags:
- Retail
- Artificial Intelligence
- Decision Intelligence
- Inventory
- Logistics
website: https://www.dropit.shop
---
