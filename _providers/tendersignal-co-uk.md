---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    event_surface_described: documented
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
  score: 1.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documented at the developer portal, but no machine‑readable contract was found.
  name: TenderSignal API
  slug: tendersignal-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/tendersignal-co-uk/plans/tendersignal-co-uk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tendersignal-co-uk-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tendersignal-co-uk/llms/tendersignal-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tendersignal-co-uk-llms.txt
- group: other
  href: https://artifacts.apis.io/tendersignal-co-uk/hosts/tendersignal-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tendersignal-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/tendersignal-co-uk/vendors/tendersignal-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tendersignal-co-uk-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tendersignal-co-uk/security/tendersignal-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tendersignal-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tendersignal.co.uk/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.tendersignal.co.uk/developers
- group: company
  title: ''
  type: Blog
  url: https://www.tendersignal.co.uk/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tendersignal.co.uk/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.tendersignal.co.uk/register?ref=nav
- group: operate
  title: ''
  type: Support
  url: https://www.tendersignal.co.uk/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tendersignal.co.uk/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tendersignal.co.uk/privacy
- group: design
  title: ''
  type: Webhooks
  url: https://www.tendersignal.co.uk/integrations/webhooks
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://www.tendersignal.co.uk/mcp
  - status: 200
    url: https://tendersignal.co.uk/
  reason: partner-login
  state: gated
created: '2026-11-26'
description: TenderSignal provides a platform for monitoring UK public sector tenders, helping businesses discover and win contracts. It aggregates tender data from UK and EU procurement portals, offering free alerts, paid plans, and tools for tracking awarded and expiring contracts. The service is operated by KK London (Designs & Fashion) Limited, registered in England and Wales.
image: https://www.tendersignal.co.uk/og-image.png
layout: provider
modified: '2026-11-26'
name: TenderSignal
nav: Providers
network: true
overview: 'TenderSignal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Procurement, United Kingdom, Software-as-a-Service, Alerts, and Public Sector.


  The TenderSignal catalog on APIs.io includes 1 Spectral governance ruleset.


  TenderSignal''s developer surface includes engineering blog, pricing, signup flow, support, and 10 more developer resources.'
plans:
- name: TenderSignal Plans Pricing
  plan_count: 3
  slug: tendersignal-co-uk-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: TenderSignal API Rules
  rule_count: 38
  severity_counts:
    error: 35
    hint: 0
    info: 2
    warn: 1
  slug: tendersignal-co-uk-rules
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 13.3
      score: 10.7
      weight: 0.15
    base: 25.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.15
  coverage:
    artifact_dirs: 16
    catalog_earned: 48.5
    catalog_earned_first_party: 12.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 1.6
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 25.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TenderSignal Domain Security
  slug: tendersignal-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tendersignal-co-uk
tags:
- Procurement
- United Kingdom
- Software-as-a-Service
- Alerts
- Public Sector
website: https://tendersignal.co.uk/
---
