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
api_count: 1
apis:
- description: Developer resources for landowners and developers provided by Transpower New Zealand.
  name: Transpower Developer Portal
  slug: transpower-developer-portal
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.transpower.co.nz/rss.xml
- group: other
  href: https://artifacts.apis.io/transpower/hosts/transpower-hosts.yml
  title: ''
  type: Hosts
  url: hosts/transpower-hosts.yml
- group: other
  href: https://artifacts.apis.io/transpower/vendors/transpower-vendors.yml
  title: ''
  type: Vendors
  url: vendors/transpower-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.transpower.co.nz/user/register
- group: company
  title: ''
  type: Newsroom
  url: https://www.transpower.co.nz/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.transpower.co.nz/our-work/landowners-and-developers/developers
- group: auth
  href: https://artifacts.apis.io/transpower/security/transpower-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transpower-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.transpower.co.nz/
- group: operate
  title: ''
  type: Support
  url: https://www.transpower.co.nz/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.transpower.co.nz/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.transpower.co.nz/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/transpower/terms/transpower-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/transpower-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/transpower/privacy/transpower-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/transpower-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/transpower/data-license/transpower-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/transpower-data-license.yml
created: '2026-09-23'
description: Transpower New Zealand is the national electricity transmission system operator, owning and operating the high‑voltage grid that delivers power across the country. It ensures reliable supply, manages grid connections, and supports New Zealand’s transition to a low‑carbon, renewable energy future. The company provides market data, system operator services, and works closely with industry, government and communities to secure the nation’s electricity infrastructure.
layout: provider
modified: '2026-10-06'
name: Transpower New Zealand
nav: Providers
network: true
overview: 'Transpower New Zealand is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Grid, Infrastructure, and New Zealand.


  Transpower New Zealand''s developer surface includes signup flow, support, and 12 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 13.2
      score: 10.0
      weight: 0.15
    base: 16.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.52
  coverage:
    artifact_dirs: 13
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - new-zealand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 15.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/transpower/transpower-2026-10-11T131139.png
security:
- kind: domain-security
  name: Transpower New Zealand Domain Security
  slug: transpower-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: transpower
tags:
- Company
- Energy
- Grid
- Infrastructure
- New Zealand
website: https://www.transpower.co.nz/
---
