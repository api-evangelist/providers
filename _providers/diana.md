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
  href: https://artifacts.apis.io/diana/plans/diana-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/diana-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/diana/changelog/diana-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/diana-changelog.yml
- group: design
  href: https://artifacts.apis.io/diana/conventions/diana-conventions.yml
  title: ''
  type: Conventions
  url: conventions/diana-conventions.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getdiana.com
- group: design
  href: https://artifacts.apis.io/diana/lifecycle/diana-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/diana-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/diana/conformance/diana-conformance.yml
  title: ''
  type: Conformance
  url: conformance/diana-conformance.yml
- group: other
  href: https://artifacts.apis.io/diana/hosts/diana-hosts.yml
  title: ''
  type: Hosts
  url: hosts/diana-hosts.yml
- group: build
  href: https://artifacts.apis.io/diana/integrations/diana-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/diana-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/diana/vendors/diana-vendors.yml
  title: ''
  type: Vendors
  url: vendors/diana-vendors.yml
- group: auth
  href: https://artifacts.apis.io/diana/security/diana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/diana-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.minikins.com/slack
- group: docs
  title: ''
  type: Documentation
  url: https://www.minikins.com/slack/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.minikins.com/slack/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.minikins.com/slack/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.minikins.com/slack/changelog
- group: operate
  title: ''
  type: Support
  url: https://www.minikins.com/slack/support
- group: operate
  title: ''
  type: Contact
  url: https://www.minikins.com/slack/contact
- group: build
  title: ''
  type: Integrations
  url: https://www.minikins.com/slack/integrations
- group: other
  title: ''
  type: Enterprise
  url: https://www.minikins.com/slack/enterprise
- group: company
  title: ''
  type: Careers
  url: https://www.minikins.com/slack/careers
- group: start
  title: ''
  type: Login
  url: https://app.getdiana.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.minikins.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.minikins.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getdiana
created: '2026-12-15'
description: Diana, from Diana Intelligence Corp. (backed by Y Combinator and General Catalyst), is an AI employee that works inside Slack. It connects the tools a team already uses to automate reporting, email, CRM updates and other recurring work. It reaches services through their integrations and uses a live browser for tools without a stable API. The company also runs the Minikins family photo app, and its legacy getdiana.com domain now redirects to minikins.com, where the Diana product is published under /slack.
image: https://www.minikins.com/og-image.png
layout: provider
modified: '2026-12-15'
name: Diana
nav: Providers
network: true
overview: 'Diana is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Slack, and Workflow Automation.


  Diana''s developer surface includes changelog, documentation, pricing, engineering blog, support, and 19 more developer resources.'
plans:
- name: Diana Plans Pricing
  plan_count: 3
  slug: diana-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Diana Rate Limits
  slug: diana-rate-limits
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 15.1
      score: 12.5
      weight: 0.15
    base: 24.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.75
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.6
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.1
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Diana Domain Security
  slug: diana-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: diana
tags:
- Company
- Artificial Intelligence
- AI Agents
- Slack
- Workflow Automation
- Business Operations
website: https://www.minikins.com/slack
---
