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
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mmob.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.mmob.com/news
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mmob.com/how-to-guides/getting-started/web-integration
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mmob.com/reference/web-sdk-reference
- group: agent
  href: https://artifacts.apis.io/mmob/well-known/mmob-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mmob-well-known.yml
- group: other
  href: https://artifacts.apis.io/mmob/hosts/mmob-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mmob-hosts.yml
- group: other
  href: https://artifacts.apis.io/mmob/vendors/mmob-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mmob-vendors.yml
- group: build
  href: https://artifacts.apis.io/mmob/packages/mmob-packages.yml
  title: ''
  type: SDKs
  url: packages/mmob-packages.yml
- group: build
  href: https://artifacts.apis.io/mmob/packages/mmob-packages.yml
  title: ''
  type: Packages
  url: packages/mmob-packages.yml
- group: auth
  href: https://artifacts.apis.io/mmob/security/mmob-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mmob-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mmob.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mmob.com/
- group: company
  title: ''
  type: Blog
  url: https://www.mmob.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mmob.com/legal-pages/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mmob.com/legal-pages/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/mmob/terms/mmob-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mmob-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mmob/privacy/mmob-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mmob-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mmob/eligibility/mmob-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mmob-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/mmob/data-license/mmob-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mmob-data-license.yml
created: '2026-10-21'
description: MMOB provides an API integration toolkit for embedded finance, enabling businesses to embed financial services quickly and securely across channels. Their platform aggregates, transforms, and orchestrates APIs from multiple partners, offering products such as onboarding, payments, and compliance tools. MMOB focuses on rapid deployment, scalability, and improving adoption rates for embedded services, targeting fintechs, banks, and enterprises seeking to enhance their product offerings with integrated financial capabilities.
image: https://cdn.prod.website-files.com/6842c05545ec90209c9ad9d4/688367b02eb18e4c29777948_opengraph.jpg
layout: provider
modified: '2026-10-21'
name: MMOB
nav: Providers
network: true
overview: 'MMOB is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Embedded Finance, API Integration, and Platform.


  MMOB''s developer surface includes getting-started guide, API reference, documentation, engineering blog, and 15 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 21.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.83
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 50.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.8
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
screenshot: https://apis.io/screenshots/mmob/mmob-2026-11-03T135913.png
security:
- kind: domain-security
  name: MMOB Domain Security
  slug: mmob-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: mmob
tags:
- Company
- Fintech
- Embedded Finance
- API Integration
- Platform
website: https://www.mmob.com/
---
