---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/manifold-freight/llms/manifold-freight-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/manifold-freight-llms.txt
- group: agent
  href: https://artifacts.apis.io/manifold-freight/well-known/manifold-freight-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/manifold-freight-well-known.yml
- group: other
  href: https://artifacts.apis.io/manifold-freight/hosts/manifold-freight-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/manifold-freight-hosts.yml
- group: build
  href: https://artifacts.apis.io/manifold-freight/integrations/manifold-freight-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/manifold-freight-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/manifold-freight/vendors/manifold-freight-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/manifold-freight-vendors.yml
- group: auth
  href: https://artifacts.apis.io/manifold-freight/security/manifold-freight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/manifold-freight-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getmanifold.ai/
- group: company
  title: ''
  type: About
  url: https://www.getmanifold.ai/about-us
- group: operate
  title: ''
  type: ContactUs
  url: https://www.getmanifold.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getmanifold.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getmanifold.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.getmanifold.ai/insights
- group: start
  title: ''
  type: Sandbox
  url: https://www.getmanifold.ai/console
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/manifold-freight
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.manifoldfreight.com/
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: Manifold Freight is a Y Combinator‑backed AI company (W24 cohort) building freight‑bidding, quoting, and automation tools for brokers and carriers. Founded in January 2024 by former Convoy engineers, the Manifold platform aggregates loads from every customer portal and inbox into a single dashboard, applies AI‑driven pricing and bidding rules, and provides spot bidding, tender acceptance, RFP tooling, reporting, and an autonomous email‑negotiation assistant called Manny. The company operates at getmanifold.ai (its site at manifoldfreight.com redirects there) and is incorporated as Manifold Freight Inc.
image: https://cdn.prod.website-files.com/65b6a69d8f16376d8520374d/6b005aa0c63d5e321e18f20b_og-home.png
layout: provider
modified: '2026-12-24'
name: Manifold Freight
nav: Providers
network: true
overview: 'Manifold Freight is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Freight, Logistics, Transportation, and Trucking.


  Manifold Freight''s developer surface includes engineering blog, sandbox, and 12 more developer resources.'
plans:
- name: Manifold Freight Plans Pricing
  plan_count: 0
  slug: manifold-freight-plans-pricing
random_paper: 32
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.2
      facet: regulatory
      mean: 20.6
      score: 19.3
      weight: 0.15
    base: 10.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.61
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Manifold Freight Domain Security
  slug: manifold-freight-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: manifold-freight
tags:
- Company
- Freight
- Logistics
- Transportation
- Trucking
- Brokerage
- Spot Market
- Artificial Intelligence
- Automation
website: https://www.getmanifold.ai/
---
