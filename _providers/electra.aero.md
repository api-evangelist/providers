---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Electra.aero Agentic Access
  operation_count: 2
  slug: electra.aero-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://electra.aero/api
  baseurl_source: declared
  conformant_ops: 2
  description: Electra newsroom and in-the-news entries.
  name: Electra.aero News API
  slug: electra.aero-news-api
artifact_total: 9
collections:
- collection_type: open
  name: Electra.aero Content API (news)
  slug: open-electra
common:
- group: other
  href: https://artifacts.apis.io/electra.aero/overlays/electra.aero-content-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/electra.aero-content-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/electra.aero/agentic-access/electra.aero-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/electra.aero-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://electra.aero/
- group: company
  title: ''
  type: Blog
  url: https://electra.aero/news
- group: operate
  title: ''
  type: Support
  url: https://electra.aero/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/electra-aero/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/ElectraAero
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Electraaero
- group: company
  title: ''
  type: Careers
  url: https://electra.aero/careers
- group: auth
  href: https://artifacts.apis.io/electra.aero/authentication/electra.aero-authentication.yml
  title: ''
  type: Authentication
  url: authentication/electra.aero-authentication.yml
- group: design
  href: https://artifacts.apis.io/electra.aero/conventions/electra.aero-conventions.yml
  title: ''
  type: Conventions
  url: conventions/electra.aero-conventions.yml
- group: design
  href: https://artifacts.apis.io/electra.aero/conformance/electra.aero-conformance.yml
  title: ''
  type: Conformance
  url: conformance/electra.aero-conformance.yml
- group: design
  href: https://artifacts.apis.io/electra.aero/lifecycle/electra.aero-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/electra.aero-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/electra.aero/packages/electra.aero-packages.yml
  title: ''
  type: Packages
  url: packages/electra.aero-packages.yml
- group: operate
  href: https://artifacts.apis.io/electra.aero/rate-limits/electra.aero-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/electra.aero-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/electra.aero/plans/electra.aero-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/electra.aero-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/electra.aero/llms/electra.aero-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/electra.aero-llms.txt
- group: agent
  href: https://artifacts.apis.io/electra.aero/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/electra.aero/security/electra.aero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/electra.aero-domain-security.yml
created: '2026-08-12'
description: Electra is an American aerospace manufacturer developing hybrid-electric "Ultra Short" aircraft that combine blown lift with hybrid-electric propulsion to take off and land in roughly 150 feet, removing the runway from regional air travel. Founded in 2020 by Dr. John Langford, the founder of Aurora Flight Sciences, with MIT professors John Hansman and Mark Drela as technical advisors, Electra flew its EL2 Goldfinch technology demonstrator in November 2023 and submitted an FAA Part 23 type-certification application for the nine-passenger EL9 Ultra Short in December 2025. The company reports more than 2,200 pre-orders from over 60 operators, and works both a commercial regional air-mobility market and a defense last-tactical-leg airlift market backed by U.S. Air Force SBIR Phase III and STTR contracts. It is headquartered in Manassas, Virginia, with operations in Cambridge, Massachusetts and Switzerland and a production facility under development at AirPark Ohio adjacent to Springfield-Beckley
  Municipal Airport. Strategic investors include Lockheed Martin Ventures, Honeywell and Safran. Electra publishes no developer program, API reference or machine-readable specification; the one public, anonymous JSON API it serves is the Statamic CMS content surface behind its newsroom, discovered and documented here by probe.
image: https://electra-aero.s3.us-east-1.amazonaws.com/electra-logo.svg
layout: provider
modified: '2026-08-12'
name: Electra.aero
nav: Providers
network: true
overview: 'Electra.aero publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: News API. Tagged areas include Aerospace, Aviation, Aircraft Manufacturing, Advanced Air Mobility, and Electric Aviation.


  The Electra.aero catalog on APIs.io includes 1 Spectral governance ruleset.


  Electra.aero''s developer surface includes engineering blog, support, YouTube channel, authentication, and 15 more developer resources.'
plans:
- name: Electra.aero Plans Pricing
  plan_count: 0
  slug: electra.aero-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Electra.aero Rate Limits
  slug: electra.aero-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Electra.aero API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: electra.aero-rules
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 29.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.26
  coverage:
    artifact_dirs: 24
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 64.4
    developer_ergonomics: 20.3
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 29.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/electra.aero/electra.aero-2026-09-02T145333.png
security:
- kind: authentication
  name: Electra.aero Authentication
  slug: electra.aero-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Electra.aero Domain Security
  slug: electra.aero-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: Read the Electra.aero newsroom
  slug: electra.aero-read-newsroom
  url: https://artifacts.apis.io/electra.aero/skills/electra.aero-read-newsroom.md
slug: electra.aero
tags:
- Aerospace
- Aviation
- Aircraft Manufacturing
- Advanced Air Mobility
- Electric Aviation
- Hybrid-Electric Propulsion
- Regional Air Mobility
- Defense
- Transportation
- Content
- Company
website: https://electra.aero/
---
