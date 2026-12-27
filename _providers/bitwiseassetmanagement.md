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
  href: https://artifacts.apis.io/bitwiseassetmanagement/hosts/bitwiseassetmanagement-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bitwiseassetmanagement-hosts.yml
- group: other
  href: https://artifacts.apis.io/bitwiseassetmanagement/vendors/bitwiseassetmanagement-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bitwiseassetmanagement-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://experts.bitwiseinvestments.com/sign-up
- group: company
  title: ''
  type: Newsroom
  url: https://bitwiseinvestments.com/newsroom
- group: docs
  title: ''
  type: Documentation
  url: https://developers.bitwiseinvestments.com/
- group: auth
  href: https://artifacts.apis.io/bitwiseassetmanagement/security/bitwiseassetmanagement-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitwiseassetmanagement-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bitwiseinvestments.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bitwiseinvestments.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bitwiseinvestments.com/privacy-policy
- group: other
  title: ''
  type: Sitemap
  url: https://bitwiseinvestments.com/sitemap
- group: commercial
  href: https://artifacts.apis.io/bitwiseassetmanagement/terms/bitwiseassetmanagement-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bitwiseassetmanagement-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bitwiseassetmanagement/privacy/bitwiseassetmanagement-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bitwiseassetmanagement-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bitwiseassetmanagement/eligibility/bitwiseassetmanagement-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bitwiseassetmanagement-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bitwiseassetmanagement/data-license/bitwiseassetmanagement-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bitwiseassetmanagement-data-license.yml
coverage:
  checked: '2026-09-28'
  detail: No OpenAPI or other machine‑readable contract found on the website or API subdomains.
  evidence:
  - status: 200
    url: https://bitwiseinvestments.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-28'
description: Bitwise Asset Management provides crypto index funds and ETFs, offering institutional and retail investors diversified exposure to the cryptocurrency market. The firm delivers research, portfolio simulation tools, and a suite of crypto‑focused investment products, operating from its headquarters in the United States and serving global clients through its website and investor portals.
image: https://www.datocms-assets.com/62087/1674679915-insights.png?auto=format&fit=max&w=1200
layout: provider
modified: '2026-09-28'
name: Bitwiseassetmanagement
nav: Providers
network: true
overview: 'Bitwiseassetmanagement is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, ETFs, Investment, and Asset Management.


  Bitwiseassetmanagement''s developer surface includes signup flow, documentation, and 12 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.62
      facet: regulatory
      mean: 20.6
      score: 16.5
      weight: 0.15
    base: 14.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.33
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 14.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bitwiseassetmanagement Domain Security
  slug: bitwiseassetmanagement-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bitwiseassetmanagement
tags:
- Company
- Cryptocurrency
- ETFs
- Investment
- Asset Management
website: https://bitwiseinvestments.com
---
