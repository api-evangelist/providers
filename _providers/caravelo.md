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
- group: design
  href: https://artifacts.apis.io/caravelo/conformance/caravelo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/caravelo-conformance.yml
- group: other
  href: https://artifacts.apis.io/caravelo/hosts/caravelo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/caravelo-hosts.yml
- group: other
  href: https://artifacts.apis.io/caravelo/vendors/caravelo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/caravelo-vendors.yml
- group: build
  href: https://artifacts.apis.io/caravelo/packages/caravelo-packages.yml
  title: ''
  type: SDKs
  url: packages/caravelo-packages.yml
- group: build
  href: https://artifacts.apis.io/caravelo/packages/caravelo-packages.yml
  title: ''
  type: Packages
  url: packages/caravelo-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.caravelo.com/legal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.caravelo.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.caravelo.com/news
- group: docs
  title: ''
  type: Documentation
  url: https://docs.caravelo.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/caravelo
- group: auth
  href: https://artifacts.apis.io/caravelo/security/caravelo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caravelo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.caravelo.com
- group: commercial
  href: https://artifacts.apis.io/caravelo/terms/caravelo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/caravelo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/caravelo/privacy/caravelo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/caravelo-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/caravelo/data-license/caravelo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/caravelo-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://api.caravelo.com/mcp
  - status: 200
    url: https://www.caravelo.com
  reason: no-developer-program
  state: none
created: '2026-10-25'
description: Caravelo provides travel subscription solutions that increase revenue and market share, reduce seasonality, and create better customer experiences. It offers a platform for travel operators to sell subscription-based travel plans, enabling flexible, recurring travel purchases and improving cash flow.
image: https://www.caravelo.com/wp-content/uploads/2023/07/Travel-subscription-company-1-1024x654.png
layout: provider
modified: '2026-10-25'
name: Caravelo
nav: Providers
network: true
overview: 'Caravelo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Subscription, Platform, and Software-as-a-Service.


  Caravelo''s developer surface includes documentation and 14 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 14.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.79
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/caravelo/caravelo-2026-11-03T123240.png
security:
- kind: domain-security
  name: Caravelo Domain Security
  slug: caravelo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: caravelo
tags:
- Company
- Travel
- Subscription
- Platform
- Software-as-a-Service
website: https://www.caravelo.com
---
