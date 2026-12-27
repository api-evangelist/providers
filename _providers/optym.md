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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: LTL transportation optimization API documented at Optym's developer portal.
  name: Optym LTL API
  slug: optym-ltl-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.optym.com/
- group: agent
  href: https://artifacts.apis.io/optym/llms/optym-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/optym-llms.txt
- group: other
  href: https://artifacts.apis.io/optym/hosts/optym-hosts.yml
  title: ''
  type: Hosts
  url: hosts/optym-hosts.yml
- group: other
  href: https://artifacts.apis.io/optym/vendors/optym-vendors.yml
  title: ''
  type: Vendors
  url: vendors/optym-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.optym.com/cookie-and-privacy/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.optym.com/in-the-news/pricing-and-buying-smarter-the-changing-nature-of-the-ltl-pricing-landscape
- group: start
  title: ''
  type: Login
  url: https://www.optym.com/log-in
- group: company
  title: ''
  type: Blog
  url: https://www.optym.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Optym
- group: auth
  href: https://artifacts.apis.io/optym/security/optym-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/optym-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/optym/security/optym-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/optym-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://optym.com
coverage:
  checked: '2026-12-17'
  detail: Documentation pages are JavaScript shells that render no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://ltldocs.optym.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Optym builds transportation optimization software for LTL, truckload, and final‑mile networks, turning complex freight decisions into optimized plans. Their solutions help shippers, carriers, and logistics providers improve efficiency, reduce costs, and enhance service levels across the supply chain.
image: https://cdn.prod.website-files.com/6a304aa62065a55c4b159e20/6a8056a72dfe53624a7633ed_OptymOpenGraph.jpg
layout: provider
modified: '2026-12-17'
name: Optym
nav: Providers
network: true
overview: 'Optym is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Transportation, Optimization, Logistics, and Freight.


  Optym''s developer surface includes pricing, engineering blog, and 10 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 15.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.08
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 15.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Optym Domain Security
  slug: optym-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Optym Trust Center
  slug: optym-trust-center
  summary_line: SOC 2, ISO 27001, CSA STAR
slug: optym
tags:
- Company
- Transportation
- Optimization
- Logistics
- Freight
website: https://optym.com
---
