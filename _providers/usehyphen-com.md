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
  href: https://artifacts.apis.io/usehyphen-com/hosts/usehyphen-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usehyphen-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/usehyphen-com/vendors/usehyphen-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usehyphen-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/usehyphen-com/packages/usehyphen-com-packages.yml
  title: ''
  type: SDKs
  url: packages/usehyphen-com-packages.yml
- group: build
  href: https://artifacts.apis.io/usehyphen-com/packages/usehyphen-com-packages.yml
  title: ''
  type: Packages
  url: packages/usehyphen-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usehyphen.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usehyphen.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.usehyphen.com/log-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/usehyphen
- group: auth
  href: https://artifacts.apis.io/usehyphen-com/security/usehyphen-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usehyphen-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usehyphen.com
- group: commercial
  href: https://artifacts.apis.io/usehyphen-com/terms/usehyphen-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/usehyphen-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/usehyphen-com/privacy/usehyphen-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/usehyphen-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/usehyphen-com/eligibility/usehyphen-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/usehyphen-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/usehyphen-com/ai-preferences/usehyphen-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/usehyphen-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/usehyphen-com/data-license/usehyphen-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/usehyphen-com-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://usehyphen.com
  reason: no-developer-program
  state: none
created: '2026-10-24'
description: Hyphen provides automated restaurant solutions for the foodservice industry, offering its Makeline system and CulinaryOS to automate meal production and augment kitchen staff. The platform includes features such as order management, inventory monitoring and forecasting, labor and operations management, and menu and recipe development. It is aimed at restaurants and foodservice operators seeking to increase productivity, reduce waste, and handle peak demand.
image: https://cdn.prod.website-files.com/65aad9ed9c946a529975e7cd/661858776ea6adf2cf5002ee_features-landing-image-50pct.jpg
layout: provider
modified: '2026-10-24'
name: Hyphen
nav: Providers
network: true
overview: Hyphen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Food Production, Kitchen Management, Order Management, Inventory Forecasting, and Labor Management.
random_paper: 29
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.7
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/usehyphen-com/usehyphen-com-2026-11-03T145529.png
security:
- kind: domain-security
  name: Hyphen Domain Security
  slug: usehyphen-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: usehyphen-com
tags:
- Food Production
- Kitchen Management
- Order Management
- Inventory Forecasting
- Labor Management
website: https://usehyphen.com
---
