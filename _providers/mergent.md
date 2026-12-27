---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.mergent.co
  baseurl_source: declared
  description: Mergent API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-22); not the provider's own document.
  name: Mergent API
  slug: mergent-api
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/mergent/rate-limits/mergent-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mergent-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mergent/plans/mergent-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mergent-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mergent/rules/mergent-rules.yml
  title: ''
  type: Spectral
  url: rules/mergent-rules.yml
- group: design
  href: https://artifacts.apis.io/mergent/vocabulary/mergent-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mergent-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mergent/conformance/mergent-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mergent-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mergent/llms/mergent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mergent-llms.txt
- group: other
  href: https://artifacts.apis.io/mergent/a2a/mergent-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mergent-a2a.yml
- group: agent
  href: https://artifacts.apis.io/mergent/well-known/mergent-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mergent-well-known.yml
- group: other
  href: https://artifacts.apis.io/mergent/hosts/mergent-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mergent-hosts.yml
- group: other
  href: https://artifacts.apis.io/mergent/vendors/mergent-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mergent-vendors.yml
- group: build
  href: https://artifacts.apis.io/mergent/packages/mergent-packages.yml
  title: ''
  type: SDKs
  url: packages/mergent-packages.yml
- group: build
  href: https://artifacts.apis.io/mergent/packages/mergent-packages.yml
  title: ''
  type: Packages
  url: packages/mergent-packages.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.mergent.co/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mergentlabs
- group: operate
  title: ''
  type: ChangeLog
  url: https://blog.mergent.co/tag/changelog
- group: company
  title: ''
  type: Blog
  url: https://blog.mergent.co/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mergent.co/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mergent.co/quickstart/nextjs
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mergent.co/
- group: auth
  href: https://artifacts.apis.io/mergent/security/mergent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mergent-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blog.mergent.co
created: '2026-12-21'
description: Mergent provides comprehensive financial data and analytics solutions for investors, researchers, and business professionals. Their platform aggregates company fundamentals, market data, and industry reports, enabling users to conduct deep financial analysis, valuation, and benchmarking across public and private entities. Mergent’s services support investment decision‑making, academic research, and corporate strategy development, delivering reliable, up‑to‑date information through APIs and web interfaces.
image: https://cdn.hashnode.com/res/hashnode/image/upload/v1745416008614/2bcf65bb-5f83-466e-851d-3b5f62e023bc.jpeg
layout: provider
modified: '2026-12-21'
name: Mergent
nav: Providers
network: true
overview: 'Mergent is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Data, and Analytics.


  The Mergent catalog on APIs.io includes 1 Spectral governance ruleset.


  Mergent''s developer surface includes pricing, changelog, engineering blog, API reference, getting-started guide, documentation, and 15 more developer resources.'
plans:
- name: Mergent Plans Pricing
  plan_count: 1
  slug: mergent-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 2
  name: Mergent Rate Limits
  slug: mergent-rate-limits
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Mergent API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: mergent-rules
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 27.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.68
  coverage:
    artifact_dirs: 17
    catalog_earned: 53.8
    catalog_earned_first_party: 16.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 37.2
    discoverability: 64.3
    operational_transparency: 38.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mergent Domain Security
  slug: mergent-domain-security
  summary_line: TLSv1.3 · HSTS
slug: mergent
tags:
- Company
- Finance
- Data
- Analytics
website: https://blog.mergent.co
---
