---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/apitraffic/well-known/apitraffic-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/apitraffic-security.txt
- group: auth
  href: https://artifacts.apis.io/apitraffic/well-known/apitraffic-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/apitraffic-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/apitraffic/well-known/apitraffic-apitraffic-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/apitraffic-apitraffic-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.apitraffic.io/security
- group: commercial
  href: https://artifacts.apis.io/apitraffic/plans/apitraffic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apitraffic-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/apitraffic/authentication/apitraffic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apitraffic-authentication.yml
- group: agent
  href: https://artifacts.apis.io/apitraffic/llms/apitraffic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apitraffic-llms.txt
- group: other
  href: https://artifacts.apis.io/apitraffic/a2a/apitraffic-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/apitraffic-a2a.yml
- group: agent
  href: https://artifacts.apis.io/apitraffic/well-known/apitraffic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apitraffic-well-known.yml
- group: other
  href: https://artifacts.apis.io/apitraffic/hosts/apitraffic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apitraffic-hosts.yml
- group: other
  href: https://artifacts.apis.io/apitraffic/vendors/apitraffic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apitraffic-vendors.yml
- group: build
  href: https://artifacts.apis.io/apitraffic/packages/apitraffic-packages.yml
  title: ''
  type: SDKs
  url: packages/apitraffic-packages.yml
- group: build
  href: https://artifacts.apis.io/apitraffic/packages/apitraffic-packages.yml
  title: ''
  type: Packages
  url: packages/apitraffic-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apitraffic.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.apitraffic.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.apitraffic.io/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apitraffic
- group: company
  title: ''
  type: Blog
  url: https://www.apitraffic.io/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.apitraffic.io/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.apitraffic.io/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://dev.apitraffic.io/
- group: auth
  href: https://artifacts.apis.io/apitraffic/security/apitraffic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apitraffic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apitraffic.io/
- group: commercial
  href: https://artifacts.apis.io/apitraffic/terms/apitraffic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apitraffic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apitraffic/privacy/apitraffic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apitraffic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/apitraffic/eligibility/apitraffic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apitraffic-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/apitraffic/data-license/apitraffic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apitraffic-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.apitraffic.io/openapi.json
  - status: null
    url: https://docs.apitraffic.io/openapi.json
  - status: null
    url: https://docs.apitraffic.io/mcp
  - status: 401
    url: https://api.apitraffic.io/mcp
  - status: 200
    url: https://apitraffic.io/
  reason: partner-login
  state: gated
created: '2026-10-20'
description: ApiTraffic simplifies API integrations, logging, monitoring, and debugging for engineering teams. Their platform streamlines workflow, provides observability tools, and helps ship faster by reducing integration overhead. The service offers a unified dashboard, real‑time metrics, and automated alerts to improve reliability and performance of API‑driven applications.
image: https://s3.us-east-1.amazonaws.com/cdn.apitraffic.io/graph-images/home.png
layout: provider
modified: '2026-10-20'
name: ApiTraffic
nav: Providers
network: true
overview: 'ApiTraffic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Integration, Monitoring, Observability, Automation, and Company.


  ApiTraffic''s developer surface includes authentication, pricing, engineering blog, API reference, getting-started guide, documentation, and 21 more developer resources.'
plans:
- name: ApiTraffic Plans Pricing
  plan_count: 3
  slug: apitraffic-plans-pricing
random_paper: 9
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 15.1
      score: 24.1
      weight: 0.15
    base: 27.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.62
  coverage:
    artifact_dirs: 18
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apitraffic/apitraffic-2026-11-03T121010.png
security:
- kind: authentication
  name: ApiTraffic Authentication
  slug: apitraffic-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ApiTraffic Domain Security
  slug: apitraffic-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: apitraffic
tags:
- Integration
- Monitoring
- Observability
- Automation
- Company
website: https://apitraffic.io/
---
