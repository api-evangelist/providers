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
  href: https://artifacts.apis.io/australian-retirement-trust/hosts/australian-retirement-trust-hosts.yml
  title: ''
  type: Hosts
  url: hosts/australian-retirement-trust-hosts.yml
- group: auth
  href: https://artifacts.apis.io/australian-retirement-trust/security/australian-retirement-trust-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/australian-retirement-trust-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.australianretirementtrust.com.au/
- group: operate
  title: ''
  type: Support
  url: https://www.australianretirementtrust.com.au/contact-us
- group: company
  title: ''
  type: News
  url: https://www.australianretirementtrust.com.au/media-releases
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.australianretirementtrust.com.au/disclaimers-and-disclosures/privacy-policy
- group: other
  title: ''
  type: Disclaimer
  url: https://www.australianretirementtrust.com.au/disclaimers-and-disclosures
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/australian-retirement-trust
- group: other
  href: https://artifacts.apis.io/australian-retirement-trust/privacy/australian-retirement-trust-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/australian-retirement-trust-privacy-policy.yml
created: '2026-10-22'
description: 'Australian Retirement Trust (ART, ABN 60 905 115 063) is an Australian superannuation fund that says it puts its 2.4 million members first with long-term investment performance, lower fees and retirement support. It offers super and retirement products, financial advice, the Member Online portal and the ART mobile app, and it also administers QSuper accounts. Its public website (art.com.au redirects to australianretirementtrust.com.au) publishes no developer portal or public API documentation. The profile was surfaced via the API Evangelist harvest backlog (source: australia-apidays-2026).'
image: https://cdne.australianretirementtrust.com.au/media/project/art/publicweb/logos/art_logo.jpg?h=1080&iar=0&w=1080
layout: provider
modified: '2026-10-22'
name: Australian Retirement Trust
nav: Providers
network: true
overview: 'Australian Retirement Trust is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Superannuation, Retirement, Financial Services, and Investment.


  Australian Retirement Trust''s developer surface includes support, product news, and 7 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 15.1
      score: 8.1
      weight: 0.15
    base: 7.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.51
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/australian-retirement-trust/australian-retirement-trust-2026-12-08T193334.png
security:
- kind: domain-security
  name: Australian Retirement Trust Domain Security
  slug: australian-retirement-trust-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: australian-retirement-trust
tags:
- Company
- Superannuation
- Retirement
- Financial Services
- Investment
- Australia
website: https://www.australianretirementtrust.com.au/
---
