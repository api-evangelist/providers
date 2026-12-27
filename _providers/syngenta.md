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
- description: Syngenta developer portal (requires login)
  name: Syngenta API
  slug: syngenta-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/syngenta/well-known/syngenta-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/syngenta-well-known.yml
- group: other
  href: https://artifacts.apis.io/syngenta/hosts/syngenta-hosts.yml
  title: ''
  type: Hosts
  url: hosts/syngenta-hosts.yml
- group: other
  href: https://artifacts.apis.io/syngenta/vendors/syngenta-vendors.yml
  title: ''
  type: Vendors
  url: vendors/syngenta-vendors.yml
- group: build
  href: https://artifacts.apis.io/syngenta/packages/syngenta-packages.yml
  title: ''
  type: SDKs
  url: packages/syngenta-packages.yml
- group: build
  href: https://artifacts.apis.io/syngenta/packages/syngenta-packages.yml
  title: ''
  type: Packages
  url: packages/syngenta-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.syngenta.com/terms-and-conditions
- group: start
  title: ''
  type: SignUp
  url: https://www.syngenta.com/syngenta-common/sign-up-popup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.syngenta.com/privacy-statement
- group: company
  title: ''
  type: Newsroom
  url: https://www.syngenta.com/media
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.syngenta.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/syngenta
- group: auth
  href: https://artifacts.apis.io/syngenta/security/syngenta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/syngenta-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.syngenta.com
- group: commercial
  href: https://artifacts.apis.io/syngenta/terms/syngenta-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/syngenta-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/syngenta/privacy/syngenta-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/syngenta-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/syngenta/eligibility/syngenta-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/syngenta-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/syngenta/data-license/syngenta-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/syngenta-data-license.yml
coverage:
  checked: '2026-10-13'
  detail: Developer portal requires login and returns 401 for OpenAPI URLs, no machine-readable spec is publicly available.
  evidence:
  - status: 401
    url: https://portal.syngenta.com/openapi.json
  reason: partner-login
  state: gated
created: '2026-10-13'
description: Syngenta is a global agribusiness that develops and markets seeds, crop protection products, and digital farming solutions. The company focuses on sustainable agriculture, research and innovation to help farmers increase productivity while reducing environmental impact. It operates worldwide, offering a portfolio that includes crop protection chemicals, seeds, biologicals, and digital tools for farm management.
image: https://www.syngenta.com/sites/default/files/2024-12/syngenta.jpg
layout: provider
modified: '2026-10-13'
name: Syngenta
nav: Providers
network: true
overview: 'Syngenta is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Seeds, Crop Protection, and Digital Farming.


  Syngenta''s developer surface includes signup flow and 16 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 17.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.87
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.9
    operational_transparency: 4.8
  previous_composite: 17.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/syngenta/syngenta-2026-11-03T144249.png
security:
- kind: domain-security
  name: Syngenta Domain Security
  slug: syngenta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: syngenta
tags:
- Company
- Agriculture
- Seeds
- Crop Protection
- Digital Farming
website: https://www.syngenta.com
---
