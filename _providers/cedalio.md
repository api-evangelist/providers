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
api_count: 1
apis:
- description: Cedalio provides AI‑powered accounts payable automation APIs. Documentation is available at the pricing page, but no machine‑readable contract was found.
  name: Cedalio API
  slug: cedalio-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/cedalio/plans/cedalio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cedalio-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/cedalio/llms/cedalio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cedalio-llms.txt
- group: other
  href: https://artifacts.apis.io/cedalio/hosts/cedalio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cedalio-hosts.yml
- group: other
  href: https://artifacts.apis.io/cedalio/vendors/cedalio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cedalio-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cedalio.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cedalio.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cedalio.com/pricing-en
- group: company
  title: ''
  type: Newsroom
  url: https://www.cedalio.com/press
- group: company
  title: ''
  type: Blog
  url: https://blog.cedalio.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cedalio
- group: auth
  href: https://artifacts.apis.io/cedalio/security/cedalio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cedalio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cedalio.com/
coverage:
  checked: '2026-12-14'
  detail: Documentation pages exist but no OpenAPI/AsyncAPI/GraphQL spec could be retrieved.
  evidence:
  - status: 200
    url: https://www.cedalio.com/pricing-en
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Cedalio is an AI‑powered accounts payable automation platform for mid‑market and enterprise companies in Latin America. It reads, matches and validates every vendor invoice before it enters your ERP, offering AI agents that extract data, perform tariff validation, 3‑way matching and anomaly detection, and integrate with ERP systems such as SAP, Oracle, TOTVS and NetSuite. Clients report up to 80% reduction in processing time and thousands of dollars saved through error detection.
image: https://www.cedalio.com/og-cedalio-en.png
layout: provider
modified: '2026-12-13'
name: Cedalio
nav: Providers
network: true
overview: 'Cedalio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Accounts Payable, Invoice Automation, and Latin America.


  Cedalio''s developer surface includes pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Cedalio Plans Pricing
  plan_count: 4
  slug: cedalio-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 17.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.07
  coverage:
    artifact_dirs: 8
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 17.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cedalio Domain Security
  slug: cedalio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cedalio
tags:
- Company
- Artificial Intelligence
- Accounts Payable
- Invoice Automation
- Latin America
website: https://cedalio.com/
---
