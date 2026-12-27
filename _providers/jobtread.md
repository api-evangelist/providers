---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: JobTread API is based on the Pave query language, a GraphQL‑like language for querying exactly what you need.
  name: JobTread API
  slug: jobtread-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/jobtread/llms/jobtread-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jobtread-llms.txt
- group: agent
  href: https://artifacts.apis.io/jobtread/well-known/jobtread-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jobtread-well-known.yml
- group: other
  href: https://artifacts.apis.io/jobtread/hosts/jobtread-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jobtread-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.jobtread.com/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jobtread.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.jobtread.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.jobtread.com/team/dan
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jobtread
- group: auth
  href: https://artifacts.apis.io/jobtread/security/jobtread-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jobtread-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jobtread.com/
- group: docs
  title: ''
  type: Documentation
  url: https://app.jobtread.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.jobtread.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.jobtread.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jobtread.com/terms
- group: operate
  title: ''
  type: Support
  url: https://app.jobtread.com/help
- group: company
  title: ''
  type: Blog
  url: https://www.jobtread.com/blog
- group: commercial
  href: https://artifacts.apis.io/jobtread/terms/jobtread-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jobtread-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jobtread/privacy/jobtread-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jobtread-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jobtread/eligibility/jobtread-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jobtread-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/jobtread/ai-preferences/jobtread-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/jobtread-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/jobtread/data-license/jobtread-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jobtread-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: Documentation is rendered but provides no machine‑readable OpenAPI, GraphQL SDL, AsyncAPI, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://app.jobtread.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: JobTread provides a cloud‑based construction estimating and project management platform. It helps contractors and remodelers plan jobs, track finances, manage resources, and integrate with tools like QuickBooks and Stripe. The SaaS solution streamlines bids, schedules, budgets, and client communication across the construction lifecycle.
image: https://www.jobtread.com/images/home/home-meta-og.png
layout: provider
modified: '2026-10-28'
name: JobTread
nav: Providers
network: true
overview: 'JobTread is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Construction, Estimating, Project Management, Software-as-a-Service, and Finance.


  JobTread''s developer surface includes signup flow, documentation, pricing, support, engineering blog, and 16 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 16.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.02
  coverage:
    artifact_dirs: 25
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 76.8
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.0
  provenance:
    conformance: unknown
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
screenshot: https://apis.io/screenshots/jobtread/jobtread-2026-11-03T134214.png
security:
- kind: authentication
  name: JobTread Authentication
  slug: jobtread-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: JobTread Domain Security
  slug: jobtread-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jobtread
tags:
- Construction
- Estimating
- Project Management
- Software-as-a-Service
- Finance
website: https://jobtread.com/
---
