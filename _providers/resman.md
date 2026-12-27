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
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.myresman.com/terms-conditions/
- group: other
  href: https://artifacts.apis.io/resman/hosts/resman-hosts.yml
  title: ''
  type: Hosts
  url: hosts/resman-hosts.yml
- group: other
  href: https://artifacts.apis.io/resman/vendors/resman-vendors.yml
  title: ''
  type: Vendors
  url: vendors/resman-vendors.yml
- group: build
  href: https://artifacts.apis.io/resman/packages/resman-packages.yml
  title: ''
  type: SDKs
  url: packages/resman-packages.yml
- group: build
  href: https://artifacts.apis.io/resman/packages/resman-packages.yml
  title: ''
  type: Packages
  url: packages/resman-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.myresman.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/myresman
- group: auth
  href: https://artifacts.apis.io/resman/security/resman-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resman-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myresman.com
- group: company
  title: ''
  type: Blog
  url: https://www.myresman.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.myresman.com/platform/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.myresman.com/contact-support
- group: commercial
  href: https://artifacts.apis.io/resman/terms/resman-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/resman-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/resman/privacy/resman-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/resman-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/resman/eligibility/resman-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/resman-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/resman/data-license/resman-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/resman-data-license.yml
coverage:
  checked: '2026-10-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the API host or docs pages.
  evidence:
  - status: 404
    url: https://api.myresman.com/openapi.json
  - status: 404
    url: https://api.myresman.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-14'
description: ResMan provides a comprehensive property management software platform serving multifamily, affordable housing, and marketing solutions. The platform offers AI-driven leasing and resident assistance, integrated accounting, budgeting, compliance, and payment tools, along with extensive integrations and a resident portal. ResMan aims to streamline property operations, improve resident experiences, and support property managers with robust reporting and automation features.
layout: provider
modified: '2026-10-14'
name: ResMan
nav: Providers
network: true
overview: 'ResMan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Property Management, Software-as-a-Service, Real Estate, Artificial Intelligence, and Multifamily.


  ResMan''s developer surface includes engineering blog, pricing, support, and 13 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 15.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.78
  coverage:
    artifact_dirs: 14
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 44.6
    operational_transparency: 4.8
  previous_composite: 14.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/resman/resman-2026-11-03T142211.png
security:
- kind: domain-security
  name: ResMan Domain Security
  slug: resman-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: resman
tags:
- Property Management
- Software-as-a-Service
- Real Estate
- Artificial Intelligence
- Multifamily
website: https://myresman.com
---
