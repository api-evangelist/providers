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
  title: Travelers
  type: ParentCompany
  url: https://apis.io/providers/travelers/
- group: company
  title: ''
  type: Website
  url: https://www.corvusinsurance.com/
- group: company
  title: ''
  type: Blog
  url: https://www.corvusinsurance.com/resources
- group: operate
  title: ''
  type: Support
  url: https://www.corvusinsurance.com/contact-us
- group: start
  title: ''
  type: Login
  url: https://travelers.corvusinsurance.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.travelers.com/about-travelers/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.travelers.com/about-travelers/privacy-statements
- group: auth
  href: https://artifacts.apis.io/corvus-insurance/security/corvus-insurance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corvus-insurance-domain-security.yml
created: '2026-07-17'
description: Corvus Insurance — now operating as Corvus by Travelers — is a cyber-insurance managing general agency and insurtech company that pairs property and casualty underwriting with security-focused data science. It offers Smart Cyber Insurance and Smart Tech Errors & Omissions coverage, a Cyber Risk Dashboard that continuously scans policyholders' external attack surface for vulnerabilities and delivers threat intelligence and remediation guidance, 24/7 incident response and claims support, and broker tooling for collaborative quoting and renewal management. Founded in 2017 and backed by Insight Partners and Obvious Ventures, Corvus was acquired by Travelers in 2024 and now operates as a Travelers company. The public site exposes marketing, broker resources, and a broker portal, but no public developer API program.
image: https://www.corvusinsurance.com/globalassets/logos/corvus-full-color.svg
layout: provider
modified: '2026-07-18'
name: Corvus Insurance
nav: Providers
network: true
overview: 'Corvus Insurance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Cyber Insurance, Cyber Risk, and Security.


  Corvus Insurance''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 16.6
      score: 7.0
      weight: 0.15
    base: 10.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.76
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 3.5
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/corvus-insurance/corvus-insurance-2026-07-25T210452.png
security:
- kind: domain-security
  name: Corvus Insurance Domain Security
  slug: corvus-insurance-domain-security
  summary_line: TLSv1.3 · DMARC
slug: corvus-insurance
tags:
- Company
- Insurance
- Cyber Insurance
- Cyber Risk
- Security
- Insurtech
- Underwriting
website: https://www.corvusinsurance.com/
---
