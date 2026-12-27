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
- description: Inspectify provides a property inspection platform but does not expose a public developer API.
  name: Inspectify API
  slug: inspectify-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/inspectify/hosts/inspectify-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inspectify-hosts.yml
- group: other
  href: https://artifacts.apis.io/inspectify/vendors/inspectify-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inspectify-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.inspectify.com/company/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.inspectify.com/company/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.inspectify.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.inspectify.com/schedule-inspector-onboarding
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Inspectify
- group: auth
  href: https://artifacts.apis.io/inspectify/security/inspectify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inspectify-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.inspectify.com
created: '2026-12-17'
description: Inspectify offers a platform that delivers property inspection services, inspection reports, valuation services, a rehab tool, and home energy reports. The service is used by commercial cost segregation firms, insurance companies, property managers, real‑estate lenders, brokerages, rental owners, and buyers or sellers, including iBuying and wholesale participants. It captures field data, standardizes it at scale, and provides it for underwriting and decision‑making.
layout: provider
modified: '2026-12-17'
name: Inspectify
nav: Providers
network: true
overview: 'Inspectify is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Inspection Services, Valuation Services, Real Estate, Property Management, and Commercial Cost Segregation.


  Inspectify''s developer surface includes engineering blog, getting-started guide, and 7 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 16.6
      score: 10.4
      weight: 0.15
    base: 12.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.96
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 60.7
    operational_transparency: 4.8
  previous_composite: 12.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Inspectify Domain Security
  slug: inspectify-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inspectify
tags:
- Inspection Services
- Valuation Services
- Real Estate
- Property Management
- Commercial Cost Segregation
- Insurance
- Home Energy Reports
- Rehab Tool
website: http://www.inspectify.com
---
