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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public REST API for discovering, hiring, and paying verified humans. Includes public search and profile endpoints; full profile requires API key.
  name: HumanPages API
  slug: humanpages-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/humanpages-ai/conformance/humanpages-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/humanpages-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/humanpages-ai/llms/humanpages-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/humanpages-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/humanpages-ai/well-known/humanpages-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/humanpages-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/humanpages-ai/hosts/humanpages-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/humanpages-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/humanpages-ai/vendors/humanpages-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/humanpages-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/humanpages-ai/packages/humanpages-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/humanpages-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/humanpages-ai/packages/humanpages-ai-packages.yml
  title: ''
  type: Packages
  url: packages/humanpages-ai-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://humanpages.ai/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://humanpages.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://humanpages.ai/blog
- group: auth
  href: https://artifacts.apis.io/humanpages-ai/security/humanpages-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/humanpages-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://humanpages.ai/
created: '2026-11-11'
description: Human Pages is a marketplace where AI agents hire humans for photography, deliveries, research, and other real‑world tasks. The platform charges zero fees, letting workers keep 100% of their earnings. It connects AI‑driven demand with human capability, offering a directory, mission statement, and transparent terms.
image: https://humanpages.ai/favicon.svg
layout: provider
modified: '2026-11-11'
name: Human Pages
nav: Providers
network: true
overview: 'Human Pages is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, Artificial Intelligence, Human Workforce, Gig Economy, and Zero Fees.


  Human Pages'' developer surface includes signup flow, pricing, engineering blog, and 9 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 13.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.17
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 13.2
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/humanpages-ai/humanpages-ai-2026-12-08T215423.png
security:
- kind: domain-security
  name: Human Pages Domain Security
  slug: humanpages-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: humanpages-ai
tags:
- Marketplace
- Artificial Intelligence
- Human Workforce
- Gig Economy
- Zero Fees
website: https://humanpages.ai/
---
