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
    consent_identity: signal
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/and-ai/plans/and-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/and-ai-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.tryandai.com/security
- group: design
  href: https://artifacts.apis.io/and-ai/lifecycle/and-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/and-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/and-ai/conformance/and-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/and-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/and-ai/llms/and-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/and-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/and-ai/hosts/and-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/and-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/and-ai/vendors/and-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/and-ai-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.tryandai.com/
- group: company
  title: ''
  type: Blog
  url: https://www.tryandai.com/blog
- group: other
  title: ''
  type: Feed
  url: https://www.tryandai.com/feed.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tryandai.com/pricing
- group: auth
  title: ''
  type: Security
  url: https://www.tryandai.com/security
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tryandai.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tryandai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tryandai.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.tryandai.com/book-demo
- group: start
  title: ''
  type: Login
  url: https://platform.tryandai.com/signin
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/102635991
- group: auth
  href: https://artifacts.apis.io/and-ai/security/and-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/and-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/and-ai/security/and-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/and-ai-domain-security.yml
created: '2026-12-09'
description: '&AI (also written And AI / AndAI, tryandai.com) is a Y Combinator-backed company, founded in 2024, that builds an AI workspace for patent litigation. In-house counsel, law firms and litigation teams use &AI to produce trial-ready work product: prior art search, invalidity analysis, claim charts, infringement detection and patent business development. The company publishes no public developer API or documentation; its product is a web application at platform.tryandai.com.'
image: https://www.tryandai.com/Logo-Design-Full-Color-Black.png
layout: provider
modified: '2026-12-09'
name: '&AI'
nav: Providers
network: true
overview: '&AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Legal Tech, Patents, and Litigation.


  &AI''s developer surface includes engineering blog, pricing, support, and 17 more developer resources.'
plans:
- name: '&AI Plans Pricing'
  plan_count: 4
  slug: and-ai-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: '&AI Rate Limits'
  slug: and-ai-rate-limits
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    base: 27.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.54
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: '&AI Domain Security'
  slug: and-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: '&AI Trust Center'
  slug: and-ai-trust-center
  summary_line: SOC 2
slug: and-ai
tags:
- Company
- Artificial Intelligence
- Legal Tech
- Patents
- Litigation
- Intellectual Property
- Prior Art Search
website: https://www.tryandai.com/
---
