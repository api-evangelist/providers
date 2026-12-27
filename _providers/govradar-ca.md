---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
- description: API documentation for Government Radar, providing access to Canadian government news data.
  name: Government Radar API
  slug: government-radar-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/govradar-ca/plans/govradar-ca-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/govradar-ca-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/govradar-ca/llms/govradar-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/govradar-ca-llms.txt
- group: other
  href: https://artifacts.apis.io/govradar-ca/hosts/govradar-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/govradar-ca-hosts.yml
- group: other
  href: https://artifacts.apis.io/govradar-ca/vendors/govradar-ca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/govradar-ca-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.govradar.ca/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.govradar.ca/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.govradar.ca/news
- group: start
  title: ''
  type: Login
  url: https://www.govradar.ca/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.govradar.ca/guides
- group: auth
  href: https://artifacts.apis.io/govradar-ca/security/govradar-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/govradar-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://govradar.ca/
coverage:
  checked: '2026-11-11'
  detail: Documentation is publicly available but no OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL spec is published.
  evidence:
  - status: 200
    url: https://www.govradar.ca/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Government Radar monitors every federal and provincial government news release in Canada, filtering them by topics, jurisdictions and custom keywords, and delivers a concise email digest each weekday morning. It serves government relations, public affairs and policy professionals with a free trial and paid subscription plans, providing timely insights for informed decision‑making.
image: https://www.govradar.ca/og-image.png
layout: provider
modified: '2026-11-10'
name: Government Radar
nav: Providers
network: true
overview: 'Government Radar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government, News, Monitoring, and Email.


  Government Radar''s developer surface includes documentation and 10 more developer resources.'
plans:
- name: Government Radar Plans Pricing
  plan_count: 2
  slug: govradar-ca-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 13.3
      score: 10.7
      weight: 0.15
    base: 17.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.02
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.0
  provenance:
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
screenshot: https://apis.io/screenshots/govradar-ca/govradar-ca-2026-12-08T213012.png
security:
- kind: domain-security
  name: Government Radar Domain Security
  slug: govradar-ca-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: govradar-ca
tags:
- Company
- Government
- News
- Monitoring
- Email
- Canada
website: https://govradar.ca/
---
