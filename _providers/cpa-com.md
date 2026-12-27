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
  href: https://artifacts.apis.io/cpa-com/hosts/cpa-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cpa-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cpa.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cpa.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cpa.com/webinars/pricing-packaging-and-finding-right-fit-your-firm
- group: company
  title: ''
  type: Newsroom
  url: https://www.cpa.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.cpa.com/team/mo-huda
- group: docs
  title: ''
  type: Documentation
  url: https://www.cpa.com/guides/building-success-sage-intacct-accountants-program
- group: company
  title: ''
  type: Blog
  url: https://www.cpa.com/blog/2026/09/21/turn-your-vision-velocity-dcpa26
- group: start
  title: ''
  type: GettingStarted
  url: https://www.cpa.com/webinars/part-1-5-engagement-setup-and-build-insights-technology-around-prep-comp-and-review
- group: auth
  href: https://artifacts.apis.io/cpa-com/security/cpa-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cpa-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cpa.com/
- group: commercial
  href: https://artifacts.apis.io/cpa-com/terms/cpa-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cpa-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cpa-com/privacy/cpa-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cpa-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cpa-com/eligibility/cpa-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cpa-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cpa-com/data-license/cpa-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cpa-com-data-license.yml
coverage:
  checked: '2026-10-11'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found at https://api.cpa.com/openapi.json (404).
  evidence:
  - status: 404
    url: https://api.cpa.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-11'
description: CPA.com, founded in 2001 as an affiliate of the American Institute of CPAs (AICPA), empowers accounting firms and finance teams for the digital age. It offers technology solutions, advisory services, and resources across practice areas such as audit, tax, and practice management. The company provides insights, research, webinars, and a community to help firms adopt innovative technologies and stay competitive.
image: https://www.cpa.com/sites/cpa/files/2020-09/cpa-logo-1200.jpg
layout: provider
modified: '2026-10-11'
name: CPA.com
nav: Providers
network: true
overview: 'CPA.com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accounting, Technology, Advisory, and Community.


  CPA.com''s developer surface includes pricing, documentation, engineering blog, getting-started guide, and 11 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 17.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.91
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 16.9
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
screenshot: https://apis.io/screenshots/cpa-com/cpa-com-2026-11-03T125458.png
security:
- kind: domain-security
  name: CPA.com Domain Security
  slug: cpa-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cpa-com
tags:
- Company
- Accounting
- Technology
- Advisory
- Community
website: https://www.cpa.com/
---
