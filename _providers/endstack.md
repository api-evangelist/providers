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
    rate_limit_signal: documented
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
- group: commercial
  href: https://artifacts.apis.io/endstack/plans/endstack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/endstack-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/endstack/hosts/endstack-hosts.yml
  title: ''
  type: Hosts
  url: hosts/endstack-hosts.yml
- group: build
  href: https://artifacts.apis.io/endstack/integrations/endstack-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/endstack-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/endstack/vendors/endstack-vendors.yml
  title: ''
  type: Vendors
  url: vendors/endstack-vendors.yml
- group: auth
  href: https://artifacts.apis.io/endstack/security/endstack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/endstack-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.endstack.com
- group: docs
  title: ''
  type: Documentation
  url: https://endstack.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://endstack.com/docs/getting-started/quickstart
- group: operate
  title: ''
  type: Support
  url: https://endstack.com/docs/support/contact-us
- group: commercial
  title: ''
  type: Pricing
  url: https://endstack.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://endstack.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://endstack.com/privacy
created: '2026-12-15'
description: Endstack is a cloud-hosted, agentic AI workspace ("the Superagent that handles all of your work — code, ops, marketing, and more"). Each workspace member gets a persistent cloud desktop running endOS, Endstack's own Linux-backed desktop environment, with a filesystem, browser, terminal, code editor and native apps, plus a built-in AI agent integrated at the operating-system level that can use files, apps, channels, skills, integrations and MCP tools under configurable autonomy and approval settings. Workspaces are reachable on web, desktop and mobile, and team plans add a shared team desktop. Backed by Y Combinator.
image: https://endstack.com/opengraph-image.png
layout: provider
modified: '2026-12-15'
name: Endstack
nav: Providers
network: true
overview: 'Endstack is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Artificial Intelligence, Cloud Desktop, and Workspace.


  Endstack''s developer surface includes documentation, getting-started guide, support, pricing, and 8 more developer resources.'
plans:
- name: Endstack Plans Pricing
  plan_count: 2
  slug: endstack-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Endstack Rate Limits
  slug: endstack-rate-limits
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    base: 18.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.82
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.8
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Endstack Domain Security
  slug: endstack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: endstack
tags:
- Company
- AI Agents
- Artificial Intelligence
- Cloud Desktop
- Workspace
- Collaboration
- Productivity
- MCP
website: https://www.endstack.com
---
