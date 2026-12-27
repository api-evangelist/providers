---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/aviron-interactive/plans/aviron-interactive-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aviron-interactive-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aviron-interactive/changelog/aviron-interactive-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aviron-interactive-changelog.yml
- group: agent
  href: https://artifacts.apis.io/aviron-interactive/llms/aviron-interactive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aviron-interactive-llms.txt
- group: other
  href: https://artifacts.apis.io/aviron-interactive/a2a/aviron-interactive-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/aviron-interactive-a2a.yml
- group: other
  href: https://artifacts.apis.io/aviron-interactive/hosts/aviron-interactive-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aviron-interactive-hosts.yml
- group: build
  href: https://artifacts.apis.io/aviron-interactive/integrations/aviron-interactive-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/aviron-interactive-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/aviron-interactive/security/aviron-interactive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aviron-interactive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.avironactive.com/
- group: company
  title: ''
  type: Blog
  url: https://www.avironactive.com/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.avironactive.com/release-notes/
- group: company
  title: ''
  type: Newsroom
  url: https://www.avironactive.com/press/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.avironactive.com/support/general/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://www.avironactive.com/support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.avironactive.com/support/faq/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.avironactive.com/support/general/term-of-service/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.avironactive.com/membership/
- group: operate
  title: ''
  type: Contact
  url: https://www.avironactive.com/contact/
- group: company
  title: ''
  type: About
  url: https://www.avironactive.com/about/
coverage:
  checked: '2026-12-09'
  detail: Aviron sells connected rowers, treadmills and bikes to consumers; its 179-page llms.txt index lists products, membership, support and release notes but no developer docs, and api.avironactive.com serves the storefront HTML, not an API.
  evidence:
  - status: 200
    url: https://www.avironactive.com/
  - status: 200
    url: https://www.avironactive.com/llms.txt
  - status: 200
    url: https://api.avironactive.com/
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: 'Aviron Interactive manufactures and sells interactive cardio equipment—including rowing machines, exercise bikes, treadmills, and a core trainer—to consumers for home use. The machines integrate built‑in touchscreens that deliver games, coach‑led classes, streaming entertainment, and competitive features that respond to workout intensity. Products are HSA/FSA eligible, come with a 20‑year warranty, and can be financed with 0% APR subject to eligibility. Aviron Interactive Inc. (brand: Aviron, Aviron Active) is based in Toronto, Canada, and publishes no public developer API; its machine-readable surfaces are an llms.txt index, an NLWeb schema map and an A2A agent card for product and membership information.'
image: https://cdn.avironactive.net/assets/storefront/aviron/Aviron%20Interactive%20Rowing%20Machine%20with%20Competitive%20Fun%20Games%20Races.jpg
layout: provider
modified: '2026-12-09'
name: Aviron Interactive
nav: Providers
network: true
overview: 'Aviron Interactive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Rowing Machines, Exercise Bikes, Treadmills, Home Fitness Equipment, and Interactive Gaming.


  Aviron Interactive''s developer surface includes changelog, engineering blog, support, pricing, and 14 more developer resources.'
plans:
- name: Aviron Interactive Plans Pricing
  plan_count: 4
  slug: aviron-interactive-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Aviron Interactive Rate Limits
  slug: aviron-interactive-rate-limits
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 19.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.53
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.5
  provenance:
    mcp: derived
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
security:
- kind: domain-security
  name: Aviron Interactive Domain Security
  slug: aviron-interactive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aviron-interactive
tags:
- Rowing Machines
- Exercise Bikes
- Treadmills
- Home Fitness Equipment
- Interactive Gaming
- HSA/FSA Eligible
- Financing
- Connected Fitness
website: https://www.avironactive.com/
---
