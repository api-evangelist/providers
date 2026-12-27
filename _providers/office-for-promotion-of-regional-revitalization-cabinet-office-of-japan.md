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
- group: other
  href: https://artifacts.apis.io/office-for-promotion-of-regional-revitalization-cabinet-office-of-japan/hosts/office-for-promotion-of-regional-revitalization-cabinet-office-of-japan-hosts.yml
  title: ''
  type: Hosts
  url: hosts/office-for-promotion-of-regional-revitalization-cabinet-office-of-japan-hosts.yml
- group: other
  href: https://artifacts.apis.io/office-for-promotion-of-regional-revitalization-cabinet-office-of-japan/vendors/office-for-promotion-of-regional-revitalization-cabinet-office-of-japan-vendors.yml
  title: ''
  type: Vendors
  url: vendors/office-for-promotion-of-regional-revitalization-cabinet-office-of-japan-vendors.yml
- group: auth
  href: https://artifacts.apis.io/office-for-promotion-of-regional-revitalization-cabinet-office-of-japan/security/office-for-promotion-of-regional-revitalization-cabinet-office-of-japan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/office-for-promotion-of-regional-revitalization-cabinet-office-of-japan-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kantei.go.jp/jp/singi/sousei/index.html
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 302
    url: https://www.kantei.go.jp/jp/singi/sousei/index.html
  reason: no-developer-program
  state: none
created: '2026-10-29'
description: The Office for Promotion of Regional Revitalization, Cabinet Office of Japan is a governmental agency tasked with formulating and implementing policies to revitalize regional economies across Japan. It coordinates with local governments, businesses, and community groups to promote sustainable development, attract investment, and address demographic challenges. The office publishes data, guidelines, and support programs aimed at enhancing regional competitiveness and quality of life.
layout: provider
modified: '2026-10-29'
name: Office for Promotion of Regional Revitalization, Cabinet Office of Japan
nav: Providers
network: true
overview: Office for Promotion of Regional Revitalization, Cabinet Office of Japan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Government, Regional Development, Japan, Economic Policy, and Community Support.
random_paper: 19
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.67
      facet: regulatory
      mean: 13.3
      score: 2.2
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.8
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 2.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Office for Promotion of Regional Revitalization, Cabinet Office of Japan Domain Security
  slug: office-for-promotion-of-regional-revitalization-cabinet-office-of-japan-domain-security
  summary_line: TLSv1.3 · HSTS
slug: office-for-promotion-of-regional-revitalization-cabinet-office-of-japan
tags:
- Government
- Regional Development
- Japan
- Economic Policy
- Community Support
- Company
website: https://www.kantei.go.jp/jp/singi/sousei/index.html
---
