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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.rigup.com
- group: company
  title: ''
  type: Blog
  url: https://www.rigup.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.rigup.com/
- group: start
  title: ''
  type: Login
  url: https://accounts.rigup.com/u/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rigup.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rigup.com/policies/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rigup
- group: auth
  href: https://artifacts.apis.io/workrise/security/workrise-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/workrise-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/workrise/security/workrise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workrise-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/workrise/well-known/workrise-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/workrise-well-known.yml
- group: build
  href: https://artifacts.apis.io/workrise/packages/workrise-packages.yml
  title: ''
  type: Packages
  url: packages/workrise-packages.yml
- group: agent
  href: https://artifacts.apis.io/workrise/llms/workrise-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workrise-llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://www.rigup.com/guides/how-to-navigate-regional-expansion-in-oil-gas
- group: commercial
  href: https://artifacts.apis.io/workrise/terms/workrise-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/workrise-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/workrise/privacy/workrise-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/workrise-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/workrise/compliance/workrise-compliance.yml
  title: ''
  type: Attestations
  url: compliance/workrise-compliance.yml
- group: other
  href: https://artifacts.apis.io/workrise/eligibility/workrise-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/workrise-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/workrise/data-license/workrise-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/workrise-data-license.yml
created: '2026-07-17'
description: Workrise - which returned to its original RigUp brand in September 2024 - is an Austin-based source-to-pay platform for the energy industry, combining vendor management, contingent workforce staffing, bid management, capital management, and field-service payments for upstream and midstream oil and gas operators. Backed by a16z and Founders Fund. The company publishes no public developer portal or API documentation; platform access is through accounts.rigup.com (OpenID Connect via Auth0), and its engineering org open-sources utilities at github.com/rigup.
image: https://cdn.prod.website-files.com/63ee2e248c2a1605888432e8/63ee2e248c2a160dbd8433dc_workrise-logo-mark.svg
layout: provider
modified: '2026-07-21'
name: Workrise
nav: Providers
network: true
overview: 'Workrise is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Oil and Gas, Workforce Management, and Vendor Management.


  Workrise''s developer surface includes engineering blog, support, documentation, and 15 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 13.2
      score: 17.7
      weight: 0.15
    base: 18.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.6
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 19.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/workrise/workrise-2026-09-02T171001.png
security:
- kind: domain-security
  name: Workrise Domain Security
  slug: workrise-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Workrise Trust Center
  slug: workrise-trust-center
  summary_line: trust center published
slug: workrise
tags:
- Company
- Energy
- Oil and Gas
- Workforce Management
- Vendor Management
- Procurement
- Source-to-Pay
- Workforce
- Software-as-a-Service
website: https://www.rigup.com
---
