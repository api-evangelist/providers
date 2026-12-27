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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://rational.to/ai-accounting-pricing.html
- group: commercial
  href: https://artifacts.apis.io/rational/plans/rational-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rational-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/rational/security/rational-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rational-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rational/security/rational-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rational-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rational.to/
- group: other
  title: ''
  type: Product
  url: https://rational.to/product.html
- group: company
  title: ''
  type: Blog
  url: https://rational.to/blog.html
- group: company
  title: ''
  type: BlogRSS
  url: https://rational.to/feed.xml
- group: operate
  title: ''
  type: Support
  url: https://rational.to/book-demo.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rational-to
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://rational.to/security.html
- group: auth
  title: ''
  type: Security
  url: https://rational.to/security.html
- group: auth
  href: https://artifacts.apis.io/rational/well-known/rational-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rational-security.txt
- group: agent
  href: https://artifacts.apis.io/rational/well-known/rational-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rational-well-known.yml
- group: agent
  href: https://artifacts.apis.io/rational/llms/rational-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rational-llms.txt
created: '2026-07-17'
description: Rational (rational.to) is a Y Combinator (S26) company building AI employees, or "AI coworkers," for accounting and finance teams. Its AI agents onboard themselves to a firm, build a company "brain," and perform recurring accounting work — accounts payable, AR collections, bookkeeping, bank reconciliation, document collection, expense review, and month-end close — while keeping postings, payment release, and policy-sensitive decisions behind explicit human approval gates with an inspectable review history. Founded in 2026 in San Francisco by Jibril Moinuddin and Christ Xu, Rational targets accounting firms and finance teams facing a structural capacity and labor shortage. As an early-stage company it currently exposes a marketing and agent-discovery surface (llms.txt, ai-discovery.json, RFC 9116 security.txt) rather than a public developer API; this profile captures that surface and will be enriched as a developer platform ships.
image: https://rational.to/favicon.png
layout: provider
modified: '2026-07-20'
name: Rational
nav: Providers
network: true
overview: 'Rational is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Accounting, and Finance.


  Rational''s developer surface includes pricing, engineering blog, support, and 12 more developer resources.'
plans:
- name: Rational Plans Pricing
  plan_count: 2
  slug: rational-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 12.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.7
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 12.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rational/rational-2026-09-02T152913.png
security:
- kind: domain-security
  name: Rational Domain Security
  slug: rational-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Rational Vulnerability Disclosure
  slug: rational-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: rational
tags:
- Company
- Artificial Intelligence
- AI Agents
- Accounting
- Finance
- Bookkeeping
- Accounts Payable
- Automation
- Fintech
- Y Combinator
website: https://rational.to/
---
