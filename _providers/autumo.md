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
- description: autumo provides intelligent IT security products and services; API details are not publicly documented.
  name: autumo API
  slug: autumo-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/autumo/hosts/autumo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autumo-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://autumo.ch/en/security/supply-chain-threats-demand-proactive-scanning
- group: auth
  href: https://artifacts.apis.io/autumo/security/autumo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autumo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://autumo.ch/
- group: docs
  title: ''
  type: Documentation
  url: https://autumo.ch/en/
- group: start
  title: ''
  type: GettingStarted
  url: https://autumo.ch/en/home/about-autumo
- group: operate
  title: ''
  type: Support
  url: https://autumo.ch/en/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://autumo.ch/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://autumo.ch/en/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/autumoswitzerland
- group: commercial
  href: https://artifacts.apis.io/autumo/terms/autumo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/autumo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/autumo/privacy/autumo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/autumo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/autumo/eligibility/autumo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/autumo-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/autumo/data-license/autumo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/autumo-data-license.yml
coverage:
  checked: '2026-10-19'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts are publicly available on autumo's domains.
  evidence:
  - status: 200
    url: https://autumo.ch/en/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-19'
description: autumo Ltd. is a Swiss technology company focused on sophisticated software, secure IT systems, and intelligent digital solutions. With over 20 years of experience, autumo develops software and technologies for businesses, especially in the financial sector, emphasizing security, privacy, independence, and sustainable technology.
image: https://autumo.ch/images/ogimage.jpg
layout: provider
modified: '2026-10-19'
name: autumo
nav: Providers
network: true
overview: 'autumo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Security, Software, and Finance.


  autumo''s developer surface includes documentation, getting-started guide, support, and 11 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 16.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.81
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 16.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/autumo/autumo-2026-11-03T121410.png
security:
- kind: domain-security
  name: autumo Domain Security
  slug: autumo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: autumo
tags:
- Company
- Technology
- Security
- Software
- Finance
website: https://autumo.ch/
---
