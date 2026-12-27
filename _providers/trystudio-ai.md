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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://trystudio.ai/use-cases/pricing-simulation
- group: auth
  href: https://artifacts.apis.io/trystudio-ai/security/trystudio-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/trystudio-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trystudio-ai/well-known/trystudio-ai-trystudio-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trystudio-ai-trystudio-security.txt
- group: auth
  href: https://artifacts.apis.io/trystudio-ai/well-known/trystudio-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trystudio-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/trystudio-ai/well-known/trystudio-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trystudio-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/trystudio-ai/hosts/trystudio-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trystudio-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/trystudio-ai/vendors/trystudio-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trystudio-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/trystudio-ai/security/trystudio-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trystudio-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trystudio-ai/security/trystudio-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trystudio-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trystudio.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trystudio.ai/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.trystudio.ai/data-request
coverage:
  checked: '2026-12-24'
  detail: trystudio.ai is a demo-gated enterprise decision-simulation site with no developer docs, API reference, pricing or llms.txt (/docs, /api, /developers and /llms.txt all 404); the only machine endpoint observed, app.trystudio.ai/api/mcp, answers 401 and is not documented or advertised.
  evidence:
  - status: 404
    url: https://www.trystudio.ai/docs
  - status: 404
    url: https://www.trystudio.ai/llms.txt
  - status: 404
    url: https://www.trystudio.ai/developers
  - status: 401
    url: https://app.trystudio.ai/api/mcp
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: 'Studio (Studio Labs Inc., Delaware; backed by Y Combinator) builds consumer decision simulation for CPG and QSR brands: it models a living society of a company''s market from first-party data and plays every version of a pricing, placement or promotion decision through it so teams can commit to the outcome customers reward. Sold as an enterprise product through demos and design partner agreements; Studio publishes no public API, developer documentation or SDKs.'
image: https://trystudio.ai/opengraph-image?8e15045bd8a2a333
layout: provider
modified: '2026-12-24'
name: Studio
nav: Providers
network: true
overview: 'Studio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Decision Simulation, Consumer Insights, Consumer Packaged Goods, and Pricing.


  Studio''s developer surface includes pricing and 11 more developer resources.'
plans:
- name: Studio Plans Pricing
  plan_count: 0
  slug: trystudio-ai-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Studio Rate Limits
  slug: trystudio-ai-rate-limits
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 10.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.31
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Studio Domain Security
  slug: trystudio-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Studio Vulnerability Disclosure
  slug: trystudio-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: trystudio-ai
tags:
- Company
- Decision Simulation
- Consumer Insights
- Consumer Packaged Goods
- Pricing
- Forecasting
- Artificial Intelligence
- Y Combinator
website: https://trystudio.ai
---
