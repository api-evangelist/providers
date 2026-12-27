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
- group: auth
  title: ''
  type: Compliance
  url: https://trust.pleom.com/
- group: auth
  href: https://artifacts.apis.io/pleom/security/pleom-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pleom-trust-center.yml
- group: other
  href: https://artifacts.apis.io/pleom/hosts/pleom-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pleom-hosts.yml
- group: build
  href: https://artifacts.apis.io/pleom/packages/pleom-packages.yml
  title: ''
  type: SDKs
  url: packages/pleom-packages.yml
- group: build
  href: https://artifacts.apis.io/pleom/packages/pleom-packages.yml
  title: ''
  type: Packages
  url: packages/pleom-packages.yml
- group: auth
  href: https://artifacts.apis.io/pleom/security/pleom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pleom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pleom.com
- group: start
  title: ''
  type: Login
  url: https://console.pleom.com/
- group: start
  title: ''
  type: SignUp
  url: https://console.pleom.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://console.pleom.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://console.pleom.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pleom.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Pleom
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://console.pleom.com/privacy
coverage:
  checked: '2026-12-23'
  detail: 'Pleom sells a login-based BI product at console.pleom.com and publishes no API docs, reference or spec: pleom.com/docs 404s, docs.pleom.com and api.pleom.com do not resolve, and its GitHub org holds only the unrelated apitoolbox library.'
  evidence:
  - status: 200
    url: https://pleom.com/
  - status: 404
    url: https://pleom.com/docs
  - status: 200
    url: https://console.pleom.com/
  - status: 200
    url: https://github.com/Pleom
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Pleom is a Y Combinator-backed agentic business intelligence platform that connects to company data sources (CRMs, data warehouses, ad platforms, SaaS tools, databases) through a data catalog, and lets teams build ETL workflows, AI-generated visualizations, no-code machine learning forecasts, data apps and natural-language Data Q&A over that data, with on-prem deployment offered. Pleom does not publish a public API reference or developer program; its GitHub org maintains apitoolbox, an open-source library for mapping service APIs into LLM tool definitions.
layout: provider
modified: '2026-12-23'
name: Pleom
nav: Providers
network: true
overview: 'Pleom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Business Intelligence, Analytics, Artificial Intelligence, and Data Integration.


  Pleom''s developer surface includes signup flow and 13 more developer resources.'
plans:
- name: Pleom Plans Pricing
  plan_count: 0
  slug: pleom-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Pleom Rate Limits
  slug: pleom-rate-limits
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 15.1
      score: 16.7
      weight: 0.15
    base: 16.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.65
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 44.6
    operational_transparency: 19.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pleom Domain Security
  slug: pleom-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Pleom Trust Center
  slug: pleom-trust-center
  summary_line: SOC 2 Type II (In Progress)
slug: pleom
tags:
- Company
- Business Intelligence
- Analytics
- Artificial Intelligence
- Data Integration
- ETL
- Machine Learning
- Y Combinator
website: https://pleom.com
---
