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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Docsum MCP, announced in the July 10, 2026 product update, lets Claude or any other MCP-compatible AI agent connect to a customer's Docsum contract repository and search, filter and analyze it. It exp
  name: Docsum MCP
  slug: docsum-mcp
artifact_total: 4
common:
- group: build
  href: https://artifacts.apis.io/docsum/integrations/docsum-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/docsum-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/docsum/plans/docsum-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/docsum-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/docsum/changelog/docsum-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/docsum-changelog.yml
- group: design
  href: https://artifacts.apis.io/docsum/conformance/docsum-conformance.yml
  title: ''
  type: Conformance
  url: conformance/docsum-conformance.yml
- group: other
  href: https://artifacts.apis.io/docsum/hosts/docsum-hosts.yml
  title: ''
  type: Hosts
  url: hosts/docsum-hosts.yml
- group: other
  href: https://artifacts.apis.io/docsum/vendors/docsum-vendors.yml
  title: ''
  type: Vendors
  url: vendors/docsum-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/docsum
- group: auth
  href: https://artifacts.apis.io/docsum/security/docsum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docsum-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.docsum.ai/
- group: company
  title: ''
  type: About
  url: https://www.docsum.ai/about
- group: company
  title: ''
  type: Blog
  url: https://www.docsum.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.docsum.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.docsum.ai/contact
- group: start
  title: ''
  type: Login
  url: https://app.docsum.ai
- group: auth
  title: ''
  type: Security
  url: https://www.docsum.ai/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.docsum.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.docsum.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.docsum.ai/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/docsum/
- group: other
  title: ''
  type: X
  url: https://x.com/DocsumAI
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/docsum
created: '2026-12-15'
description: 'Docsum, Inc. builds an AI contract review and negotiation platform that its site calls the operating system for in-house legal: agentic contract intake, AI-assisted review and redlining, obligations tracking, AI chat over agreements, and a contract repository that tracks which agreements are real, final and fully executed. It serves legal, sales, finance and procurement teams, is backed by Y Combinator, and reports SOC 2 Type II and CASA certification. No public developer API or API documentation is published on docsum.ai.'
image: https://framerusercontent.com/assets/WZSh12qRoAVijvKki6FDHi081I.png
layout: provider
modified: '2026-12-15'
name: Docsum
nav: Providers
network: true
overview: 'Docsum is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal Tech, Contract Management, Contract Review, and Artificial Intelligence.


  Docsum''s developer surface includes changelog, engineering blog, pricing, support, and 17 more developer resources.'
plans:
- name: Docsum Plans Pricing
  plan_count: 3
  slug: docsum-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Docsum Rate Limits
  slug: docsum-rate-limits
score:
  band: thin
  composite: 27.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    base: 26.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.73
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.4
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Docsum Domain Security
  slug: docsum-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: docsum
tags:
- Company
- Legal Tech
- Contract Management
- Contract Review
- Artificial Intelligence
- Contract Lifecycle Management
- Y Combinator
website: https://www.docsum.ai/
---
