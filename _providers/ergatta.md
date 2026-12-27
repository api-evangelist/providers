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
  url: https://ergatta.com/
- group: company
  title: ''
  type: About
  url: https://ergatta.com/pages/about-us
- group: company
  title: ''
  type: Blog
  url: https://ergatta.com/pages/blog-home
- group: operate
  title: ''
  type: Support
  url: https://ergatta.com/pages/faqs
- group: operate
  title: ''
  type: HelpCenter
  url: https://ergatta.com/pages/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ergatta.com/pages/ergatta-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ergatta.com/pages/privacy-policy
- group: auth
  href: https://artifacts.apis.io/ergatta/security/ergatta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ergatta-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ergatta/well-known/ergatta-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ergatta-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/ergatta/terms/ergatta-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ergatta-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ergatta/privacy/ergatta-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ergatta-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ergatta/eligibility/ergatta-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ergatta-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ergatta/ai-preferences/ergatta-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ergatta-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ergatta/data-license/ergatta-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ergatta-data-license.yml
created: '2026-07-17'
description: Ergatta is a connected-fitness company that makes game-based home rowing machines, pairing WaterRower-derived water-resistance hardware handcrafted in Rhode Island with a gamified software platform of interactive challenges (Endeavor, Meteor, Wavelength), live and on-demand races, scenic rows, coached classes, and custom workouts. Ergatta sells the Luxe and Lite rowers plus upgrade kits for existing WaterRower and Concept2 machines, delivered through a Shopify-hosted direct-to-consumer storefront with a membership subscription. Ergatta does not publish a public developer API; this API Evangelist profile captures its public web surface and identity for network discovery.
image: https://ergatta.com/cdn/shop/files/Ergatta_Mark_WithWordmark_White_e578b945-4a57-419f-b718-162f6c778d87_1200x1200.png?v=1658874243
layout: provider
mcp_servers:
- description: Remote MCP server at api.ergatta.com over HTTP.
  name: Ergatta MCP Server
  slug: ergatta
modified: '2026-07-19'
name: Ergatta
nav: Providers
network: true
overview: 'Ergatta is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Connected Fitness, Rowing, Fitness, and Hardware.


  Ergatta''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 13.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.63
  coverage:
    artifact_dirs: 11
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
  previous_composite: 13.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ergatta/ergatta-2026-08-07T165005.png
security:
- kind: domain-security
  name: Ergatta Domain Security
  slug: ergatta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ergatta
tags:
- Company
- Connected Fitness
- Rowing
- Fitness
- Hardware
- Gaming
- Consumer
- Direct to Consumer
website: https://ergatta.com/
---
