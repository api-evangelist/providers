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
- group: company
  title: ''
  type: Blog
  url: https://www.tuza.ai/blog/
- group: company
  title: ''
  type: Website
  url: https://www.tuza.ai
- group: operate
  title: ''
  type: Support
  url: https://www.tuza.ai/contact
- group: auth
  href: https://artifacts.apis.io/tuza/security/tuza-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tuza-domain-security.yml
created: '2026-07-17'
description: Tuza is a banking automation platform that orchestrates AI agents, customers and workflows to eliminate the manual processes that slow banks down. Originally launched in the UK at tuza.co.uk as a card-payment fee comparison and switching service for merchants, the company has repositioned as Tuza AI, delivering agentic automation for banks. It is an early-stage, venture-backed fintech (backed by Northzone) building a product that connects AI agents with core banking operations and customer-facing workflows. As of this profile Tuza publishes a marketing and careers site only — no public API, developer portal, SDKs, or documentation surface has been released yet, so this record captures verified company identity plus a domain-security probe.
image: https://www.tuza.ai/og-image.jpg
layout: provider
modified: '2026-10-06'
name: Tuza
nav: Providers
network: true
overview: 'Tuza is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Banking, AI Agents, and Automation.


  Tuza''s developer surface includes engineering blog, support, and 2 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.79
      facet: regulatory
      mean: 20.4
      score: 1.8
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.21
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tuza/tuza-2026-10-11T193051.png
security:
- kind: domain-security
  name: Tuza Domain Security
  slug: tuza-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tuza
tags:
- Company
- Fintech
- Banking
- AI Agents
- Automation
- Workflow Automation
- United Kingdom
website: https://www.tuza.ai
---
