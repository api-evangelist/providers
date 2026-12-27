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
- group: auth
  href: https://artifacts.apis.io/pollinate/security/pollinate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pollinate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pollinate.global/
- group: company
  title: ''
  type: About
  url: https://www.pollinate.global/about
- group: other
  title: ''
  type: Platform
  url: https://www.pollinate.global/platform
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pollinate.global/privacy-cookie-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pollinate.global/terms-conditions
- group: company
  title: ''
  type: LinkedIn
  url: https://uk.linkedin.com/company/pollinateint
- group: commercial
  href: https://artifacts.apis.io/pollinate/terms/pollinate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pollinate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pollinate/privacy/pollinate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pollinate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pollinate/eligibility/pollinate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pollinate-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/pollinate/data-license/pollinate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pollinate-data-license.yml
created: '2026-07-17'
description: Pollinate is a London-headquartered financial technology company that builds a cloud-based, bank-grade digital experience platform helping banks and payment processors reinvent merchant acquiring and value-added services for their small and medium business (SMB) customers. The platform wraps around a bank's legacy payment systems to deliver dynamic merchant onboarding, a bank-branded Merchant Command Center dashboard (transaction reconciliation, dispute management, statements, service discovery), integrated merchant services inside online banking, and ISV enablement. Built on Microsoft Azure and open-banking ready, it powers live bank deployments including Tyl by NatWest (UK), NAB Hive (Australia), and Tyl by CIBC (Canada), with clients including Truist and partners including Fiserv, Endava, and Dun & Bradstreet. Pollinate's APIs are private and partner-facing; it does not publish a public developer portal or OpenAPI.
image: https://cdn.prod.website-files.com/65cc9097bff44e535356c127/661547af7d0418119eb586c5_favicon-32x32.png
layout: provider
modified: '2026-07-20'
name: Pollinate
nav: Providers
network: true
overview: Pollinate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Merchant Acquiring, Merchant Services, and Banking.
random_paper: 8
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 10.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.33
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 9.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pollinate/pollinate-2026-09-02T151654.png
security:
- kind: domain-security
  name: Pollinate Domain Security
  slug: pollinate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pollinate
tags:
- Company
- Payments
- Merchant Acquiring
- Merchant Services
- Banking
- Fintech
- Small Business
- Digital Experience Platform
website: https://www.pollinate.global/
---
