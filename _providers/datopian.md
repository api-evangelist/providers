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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Datopian provides a CKAN Action API documented via the openapi.yaml in their ckanext-openapidocs repository, but the API spec does not belong to Datopian. The developer portal at https://portal.datopi
  name: Datopian API
  slug: datopian-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/datopian/hosts/datopian-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datopian-hosts.yml
- group: other
  href: https://artifacts.apis.io/datopian/vendors/datopian-vendors.yml
  title: ''
  type: Vendors
  url: vendors/datopian-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.datopian.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.datopian.com/playbook/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.datopian.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.datopian.com/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.datopian.com/
- group: company
  title: ''
  type: Blog
  url: https://www.datopian.com/blog
- group: auth
  href: https://artifacts.apis.io/datopian/security/datopian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datopian-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.datopian.com
- group: commercial
  href: https://artifacts.apis.io/datopian/terms/datopian-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/datopian-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/datopian/privacy/datopian-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/datopian-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/datopian/eligibility/datopian-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/datopian-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/datopian/data-license/datopian-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/datopian-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.datopian.com
  reason: no-developer-program
  state: none
created: '2026-10-13'
description: 'Datopian is a company surfaced via the API Evangelist harvest backlog (source: tag-qc) and added to the network as a stub for full-pipeline profiling.'
image: https://www.datopian.com/assets/images/homepage.png
layout: provider
modified: '2026-10-13'
name: Datopian
nav: Providers
network: true
overview: 'Datopian is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Datopian''s developer surface includes support, pricing, engineering blog, and 11 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 22.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.18
  coverage:
    artifact_dirs: 13
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 16.3
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 21.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/datopian/datopian-2026-11-03T130320.png
security:
- kind: domain-security
  name: Datopian Domain Security
  slug: datopian-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: datopian
tags:
- Company
website: https://www.datopian.com
---
