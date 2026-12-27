---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- description: API for Jepto marketing reporting platform, documented at docs.jepto.com
  name: Jepto API
  slug: api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/jepto-com/plans/jepto-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jepto-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.jepto.com/security
- group: agent
  href: https://artifacts.apis.io/jepto-com/llms/jepto-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jepto-com-llms.txt
- group: other
  href: https://artifacts.apis.io/jepto-com/hosts/jepto-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jepto-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/jepto-com/vendors/jepto-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jepto-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.jepto.com/sign-up
- group: auth
  title: ''
  type: Security
  url: https://www.jepto.com/security
- group: operate
  title: ''
  type: Roadmap
  url: https://feedback.jepto.com/roadmap
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.jepto.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.jepto.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.jepto.com/
- group: auth
  href: https://artifacts.apis.io/jepto-com/security/jepto-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/jepto-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/jepto-com/security/jepto-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jepto-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jepto-com/security/jepto-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jepto-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jepto.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.jepto.com/help
- group: commercial
  title: ''
  type: Pricing
  url: https://www.jepto.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jepto.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jepto.com/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.jepto.com/graphql
  - status: 403
    url: https://docs.jepto.com/mcp
  - status: 200
    url: https://jepto.com/
  reason: partner-login
  state: gated
created: '2026-11-12'
description: Jepto provides a Marketing Reporting & Analytics Platform that unifies data from multiple advertising and analytics sources. Using AI, it generates client-ready reports, natural‑language data chat, automated monitoring, anomaly detection, and forecasting. The platform offers a no‑code workflow engine, integrations with Google Ads, Facebook, LinkedIn, TikTok, and many others, plus a MCP server for developers to query and act on marketing data across sources.
image: https://cdn.prod.website-files.com/5c789285be5f9ff0ff05235d/6098b4aeacee21208f4cb082_Open%20Graph%20-%20Jepto.png
layout: provider
modified: '2026-11-12'
name: Jepto
nav: Providers
network: true
overview: 'Jepto is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketing, Analytics, Artificial Intelligence, Reporting, and Integration.


  Jepto''s developer surface includes signup flow, changelog, engineering blog, documentation, getting-started guide, pricing, and 13 more developer resources.'
plans:
- name: Jepto Plans Pricing
  plan_count: 4
  slug: jepto-com-plans-pricing
random_paper: 30
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    base: 25.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.3
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.3
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jepto-com/jepto-com-2026-12-08T221712.png
security:
- kind: domain-security
  name: Jepto Domain Security
  slug: jepto-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Jepto Vulnerability Disclosure
  slug: jepto-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Jepto Trust Center
  slug: jepto-com-trust-center
  summary_line: GDPR, CSA STAR
slug: jepto-com
tags:
- Marketing
- Analytics
- Artificial Intelligence
- Reporting
- Integration
website: https://www.jepto.com/
---
