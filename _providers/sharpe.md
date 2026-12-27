---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/sharpe/plans/sharpe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sharpe-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sharpe/conformance/sharpe-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sharpe-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sharpe/llms/sharpe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sharpe-llms.txt
- group: other
  href: https://artifacts.apis.io/sharpe/hosts/sharpe-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sharpe-hosts.yml
- group: build
  href: https://artifacts.apis.io/sharpe/integrations/sharpe-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sharpe-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sharpe/vendors/sharpe-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sharpe-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://sharpe.sh
- group: docs
  title: ''
  type: Documentation
  url: https://sharpe.sh/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://sharpe.sh/docs/introduction
- group: commercial
  title: ''
  type: Pricing
  url: https://sharpe.sh/pricing
- group: auth
  title: ''
  type: Security
  url: https://sharpe.sh/security
- group: company
  title: ''
  type: About
  url: https://sharpe.sh/about
- group: company
  title: ''
  type: Careers
  url: https://sharpe.sh/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sharpe.sh/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sharpe.sh/legal
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sharpe-tech
- group: auth
  href: https://artifacts.apis.io/sharpe/security/sharpe-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sharpe-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sharpe/security/sharpe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sharpe-domain-security.yml
created: '2026-12-23'
description: Sharpe (operated by Lumenary, Inc.) is an AI research agent for quantitative finance. It explores petabyte-scale datasets, applies rigorous statistical methodology, and delivers publication-ready Jupyter notebooks with cited data and reproducible code, with data sources and connectors, chats and workspaces, a data catalog and memories. Built by engineers and researchers from Jane Street, IMC and Palantir and backed by Y Combinator.
image: https://sharpe.sh/og-image.png
layout: provider
modified: '2026-12-23'
name: Sharpe
nav: Providers
network: true
overview: 'Sharpe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Quantitative Finance, and Financial Research.


  Sharpe''s developer surface includes documentation, getting-started guide, pricing, and 15 more developer resources.'
plans:
- name: Sharpe Plans Pricing
  plan_count: 4
  slug: sharpe-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Sharpe Rate Limits
  slug: sharpe-rate-limits
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 22.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.59
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sharpe Domain Security
  slug: sharpe-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: trust-center
  name: Sharpe Trust Center
  slug: sharpe-trust-center
  summary_line: trust center published
slug: sharpe
tags:
- Company
- Artificial Intelligence
- AI Agents
- Quantitative Finance
- Financial Research
- Data Analysis
- Jupyter Notebooks
- Y Combinator
website: https://sharpe.sh
---
