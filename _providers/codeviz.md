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
- group: operate
  href: https://artifacts.apis.io/codeviz/changelog/codeviz-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/codeviz-changelog.yml
- group: other
  href: https://artifacts.apis.io/codeviz/hosts/codeviz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/codeviz-hosts.yml
- group: other
  href: https://artifacts.apis.io/codeviz/vendors/codeviz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/codeviz-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.codeviz.ai/status
- group: commercial
  title: ''
  type: Pricing
  url: https://www.codeviz.ai/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://www.codeviz.ai/use-cases/documentation
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.codeviz.ai/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.codeviz.ai/use-cases/onboarding
- group: auth
  href: https://artifacts.apis.io/codeviz/security/codeviz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codeviz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.codeviz.ai/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.codeviz.ai/
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: CodeViz provides intelligent code visualization tools that help developers understand their codebases at a glance. The platform offers visual diffs, metrics, and insights to improve code quality, streamline reviews, and accelerate development workflows.
layout: provider
modified: '2026-12-14'
name: CodeViz
nav: Providers
network: true
overview: 'CodeViz is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Developer Productivity, Architecture Modeling, Collaboration, and Software Engineering.


  CodeViz''s developer surface includes changelog, pricing, documentation, getting-started guide, and 6 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 15.1
      score: 4.2
      weight: 0.15
    base: 13.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.53
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 35.7
    operational_transparency: 28.6
  previous_composite: 11.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CodeViz Domain Security
  slug: codeviz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: codeviz
tags:
- Developer Productivity
- Architecture Modeling
- Collaboration
- Software Engineering
website: https://www.codeviz.ai/
---
