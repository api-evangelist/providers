---
access_model:
  confidence: high
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Bavlio platform
  name: Bavlio API
  slug: bavlio-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/bavlio-com/rules/bavlio-com-rules.yml
  title: ''
  type: Spectral
  url: rules/bavlio-com-rules.yml
- group: design
  href: https://artifacts.apis.io/bavlio-com/errors/bavlio-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bavlio-com-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/bavlio-com/rate-limits/bavlio-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bavlio-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bavlio-com/plans/bavlio-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bavlio-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bavlio-com/conventions/bavlio-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bavlio-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/bavlio-com/authentication/bavlio-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bavlio-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/bavlio-com/conformance/bavlio-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bavlio-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bavlio-com/llms/bavlio-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bavlio-com-llms.txt
- group: other
  href: https://artifacts.apis.io/bavlio-com/hosts/bavlio-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bavlio-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/bavlio-com/vendors/bavlio-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bavlio-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bavlio.com/terms
- group: operate
  title: ''
  type: Support
  url: https://bavlio.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bavlio.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bavlio.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://bavlio.com/docs/api-reference/workspaces/update-workspace-setup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Bavlio
- group: auth
  href: https://artifacts.apis.io/bavlio-com/security/bavlio-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bavlio-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bavlio.com/
- group: docs
  title: ''
  type: Documentation
  url: https://bavlio.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://bavlio.com/docs/api-reference/introduction
- group: commercial
  title: ''
  type: Pricing
  url: https://bavlio.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://bavlio.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://bavlio.com/auth
- group: commercial
  href: https://artifacts.apis.io/bavlio-com/terms/bavlio-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bavlio-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bavlio-com/privacy/bavlio-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bavlio-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bavlio-com/eligibility/bavlio-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bavlio-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bavlio-com/data-license/bavlio-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bavlio-com-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.bavlio.com/openapi.json
  - status: 401
    url: https://api.bavlio.com/mcp
  - status: 200
    url: https://bavlio.com/
  reason: partner-login
  state: gated
created: '2026-11-02'
description: Bavlio is an AI-powered sales outreach platform that researches every lead and writes personalized cold email and LinkedIn campaigns for your team. It automates prospecting, enabling sales teams to scale outreach with AI-generated content, improving response rates and saving time.
image: https://bavlio.com/og/default-v4.png
layout: provider
modified: '2026-11-02'
name: Bavlio
nav: Providers
network: true
overview: 'Bavlio publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Sales, Outreach, Automation, and Lead Generation.


  The Bavlio catalog on APIs.io includes 1 Spectral governance ruleset.


  Bavlio''s developer surface includes authentication, support, getting-started guide, documentation, API reference, pricing, engineering blog, and 20 more developer resources.'
plans:
- name: Bavlio Plans Pricing
  plan_count: 5
  slug: bavlio-com-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 4
  name: Bavlio Rate Limits
  slug: bavlio-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Bavlio API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: bavlio-com-rules
score:
  band: developing
  composite: 39.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.68
  coverage:
    artifact_dirs: 23
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.7
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Bavlio Authentication
  slug: bavlio-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Bavlio Domain Security
  slug: bavlio-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bavlio-com
tags:
- Artificial Intelligence
- Sales
- Outreach
- Automation
- Lead Generation
- Company
website: https://bavlio.com/
---
