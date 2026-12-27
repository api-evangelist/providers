---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/getjobzi-com/plans/getjobzi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getjobzi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getjobzi-com/conformance/getjobzi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getjobzi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getjobzi-com/llms/getjobzi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getjobzi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/getjobzi-com/hosts/getjobzi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getjobzi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getjobzi-com/vendors/getjobzi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getjobzi-com-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://getjobzi.com/blog/5/How%20can%20an%20AI%20Assistant%20Get%20me%20a%20Job
- group: auth
  href: https://artifacts.apis.io/getjobzi-com/security/getjobzi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getjobzi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getjobzi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://getjobzi.com/about-us
- group: commercial
  title: ''
  type: Pricing
  url: https://getjobzi.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getjobzi.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getjobzi.com/privacy-notice
coverage:
  checked: '2026-11-10'
  detail: Provider website offers only HTML documentation with no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://getjobzi.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: GetJobzi provides an AI‑powered Jobseeker Support System that aggregates UK job postings, applies data insights to identify high‑paying, well‑matched roles, and automates applications. The platform offers resume templates, cover‑letter builders, market trend analytics, and tools for employers to manage candidate replies, all aimed at streamlining the job‑search process for candidates across major UK cities.
layout: provider
modified: '2026-11-09'
name: GetJobzi
nav: Providers
network: true
overview: 'GetJobzi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Job Search, Resume Tools, and UK Market.


  GetJobzi''s developer surface includes engineering blog, documentation, pricing, and 9 more developer resources.'
plans:
- name: GetJobzi Plans Pricing
  plan_count: 2
  slug: getjobzi-com-plans-pricing
random_paper: 26
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 18.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.93
  coverage:
    artifact_dirs: 12
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getjobzi-com/getjobzi-com-2026-12-08T212106.png
security:
- kind: domain-security
  name: GetJobzi Domain Security
  slug: getjobzi-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: getjobzi-com
tags:
- Company
- Artificial Intelligence
- Job Search
- Resume Tools
- UK Market
website: https://getjobzi.com/
---
