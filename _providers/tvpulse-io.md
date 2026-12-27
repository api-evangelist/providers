---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: TVPulse API provides access to AI‑powered TV analytics data. Documentation is at https://tvpulse.io/help. No machine‑readable contract was found; the docs are HTML pages rendered by JavaScript.
  name: TVPulse API
  slug: tvpulse-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/tvpulse-io/plans/tvpulse-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tvpulse-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/tvpulse-io/authentication/tvpulse-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tvpulse-io-authentication.yml
- group: other
  href: https://artifacts.apis.io/tvpulse-io/hosts/tvpulse-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tvpulse-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/tvpulse-io/vendors/tvpulse-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tvpulse-io-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://tvpulse.io/register
- group: auth
  title: ''
  type: Security
  url: https://tvpulse.io/help/tvpulse/security/data-handling
- group: commercial
  title: ''
  type: Pricing
  url: https://tvpulse.io/help/tvpulse/pricing/plans-comparison
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.tvpulse.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://tvpulse.io/help/tvpulse/getting-started/what-is-tvpulse
- group: auth
  href: https://artifacts.apis.io/tvpulse-io/security/tvpulse-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tvpulse-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tvpulse.io/
- group: docs
  title: ''
  type: Documentation
  url: https://tvpulse.io/help
- group: company
  title: ''
  type: Blog
  url: https://tvpulse.io/blogs
- group: operate
  title: ''
  type: Contact
  url: https://tvpulse.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://infinimind.io/ja/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://infinimind.io/ja/privacy-policy
coverage:
  checked: '2026-11-27'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec extraction.
  evidence:
  - status: 200
    url: https://tvpulse.io/help
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: TVPulse provides AI‑powered TV analytics, continuously recording nationwide terrestrial broadcasts in Japan. Users can query program audio and on‑screen text via AI agents such as ChatGPT, Claude, or Microsoft Copilot. The service offers a 7‑day free trial and a single paid plan (¥22,000/month) that delivers searchable video, audio, and subtitle data to enhance media workflows and AI‑driven content discovery.
image: https://tvpulse.io/og/tvpulse-og.png
layout: provider
modified: '2026-11-27'
name: TVPulse
nav: Providers
network: true
overview: 'TVPulse is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, TV-Analytics, Japan, and Media.


  TVPulse''s developer surface includes authentication, signup flow, pricing, getting-started guide, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: TVPulse Plans Pricing
  plan_count: 1
  slug: tvpulse-io-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 23.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.8
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TVPulse Authentication
  slug: tvpulse-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: TVPulse Domain Security
  slug: tvpulse-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tvpulse-io
tags:
- Company
- Artificial Intelligence
- TV-Analytics
- Japan
- Media
- MCP
website: https://tvpulse.io/
---
