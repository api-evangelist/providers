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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for creating and managing physical letter orders, checking balances and order status. Requires bearer API key and approved account.
  name: Send Letters Online API
  slug: send-letters-online-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/sendlettersonline-co-uk/llms/sendlettersonline-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sendlettersonline-co-uk-llms.txt
- group: agent
  href: https://artifacts.apis.io/sendlettersonline-co-uk/llms/sendletteronline-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sendletteronline-co-uk-llms.txt
- group: agent
  href: https://artifacts.apis.io/sendlettersonline-co-uk/well-known/sendlettersonline-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sendlettersonline-co-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/sendlettersonline-co-uk/hosts/sendlettersonline-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sendlettersonline-co-uk-hosts.yml
- group: auth
  href: https://artifacts.apis.io/sendlettersonline-co-uk/security/sendlettersonline-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sendlettersonline-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sendlettersonline.co.uk
- group: docs
  title: ''
  type: Documentation
  url: https://sendlettersonline.co.uk/developers
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sendlettersonline.co.uk/developers
- group: docs
  title: ''
  type: APIReference
  url: https://sendlettersonline.co.uk/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://sendlettersonline.co.uk/how-it-works
- group: operate
  title: ''
  type: Support
  url: https://sendlettersonline.co.uk/help
- group: company
  title: ''
  type: Blog
  url: https://sendlettersonline.co.uk/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://sendlettersonline.co.uk/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sendlettersonline.co.uk/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sendlettersonline.co.uk/legal/privacy
coverage:
  checked: '2026-11-21'
  detail: The developers page documents the REST API but provides no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://sendlettersonline.co.uk/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Send Letters Online provides a UK‑based service that lets individuals and businesses send physical letters via an online platform. Users can compose, upload, or select from templates, choose delivery options such as First Class, Signed‑For, Tracked or Special Delivery, and have the letters printed and posted through Royal Mail. The service supports a wide range of destinations including government bodies (HMRC, DVLA, Companies House), courts, landlords and insurers. An API enables bulk letter creation, balance checks and order status polling for approved accounts, facilitating automated statutory notices and customer communications.
image: https://sendlettersonline.co.uk/opengraph.jpg
layout: provider
modified: '2026-11-21'
name: Send Letters Online
nav: Providers
network: true
overview: 'Send Letters Online is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Letters, Postal, and United Kingdom.


  Send Letters Online''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 9 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 20.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.55
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Send Letters Online Domain Security
  slug: sendlettersonline-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sendlettersonline-co-uk
tags:
- Company
- Letters
- Postal
- United Kingdom
website: https://sendlettersonline.co.uk
---
