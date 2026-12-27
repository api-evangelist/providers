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
  href: https://artifacts.apis.io/freemarkethealth/hosts/freemarkethealth-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freemarkethealth-hosts.yml
- group: other
  href: https://artifacts.apis.io/freemarkethealth/vendors/freemarkethealth-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freemarkethealth-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.freemarkethealth.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.freemarkethealth.com/terms-of-use?hsLang=en
- group: operate
  title: ''
  type: StatusPage
  url: https://status.freemarkethealth.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.freemarkethealth.com/privacy-policy?hsLang=en
- group: company
  title: ''
  type: Newsroom
  url: https://www.freemarkethealth.com/news
- group: start
  title: ''
  type: Login
  url: https://www.freemarkethealth.com/log-in
- group: auth
  href: https://artifacts.apis.io/freemarkethealth/security/freemarkethealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freemarkethealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.freemarkethealth.com
coverage:
  checked: '2026-12-02'
  detail: No public API documentation or machine-readable contracts were found on any discovered host.
  evidence:
  - status: 404
    url: https://api.freemarkethealth.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-02'
description: Free Market Health (FMH) is a care‑driven marketplace founded in 2019 and headquartered in Pittsburgh, PA. It connects payers, pharmacies, pharma companies, and providers to streamline specialty prescription care, improving visibility, affordability, and patient access. FMH’s platform orchestrates the prescription process, offering analytics, workflow flexibility, and network coordination to ensure treatments start faster and stay on track.
layout: provider
modified: '2026-12-02'
name: Freemarkethealth
nav: Providers
network: true
overview: Freemarkethealth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Marketplace, Specialty Pharmacy, and Payers.
random_paper: 12
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 13.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.34
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freemarkethealth/freemarkethealth-2026-12-08T210758.png
security:
- kind: domain-security
  name: Freemarkethealth Domain Security
  slug: freemarkethealth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: freemarkethealth
tags:
- Company
- Healthcare
- Marketplace
- Specialty Pharmacy
- Payers
website: https://www.freemarkethealth.com
---
