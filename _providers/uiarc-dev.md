---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Arc UI provides a React component library with an API documented in guides and pricing pages.
  name: Arc UI API
  slug: arc-ui-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/uiarc-dev/plans/uiarc-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uiarc-dev-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/uiarc-dev/cli/uiarc-dev-cli.yml
  title: ''
  type: CLI
  url: cli/uiarc-dev-cli.yml
- group: auth
  href: https://artifacts.apis.io/uiarc-dev/authentication/uiarc-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uiarc-dev-authentication.yml
- group: agent
  href: https://artifacts.apis.io/uiarc-dev/llms/uiarc-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uiarc-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/uiarc-dev/well-known/uiarc-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uiarc-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/uiarc-dev/hosts/uiarc-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uiarc-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/uiarc-dev/vendors/uiarc-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/uiarc-dev-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://uiarc.dev/components/blocks/webhooks
- group: operate
  title: ''
  type: Support
  url: https://uiarc.dev/components/screens/help-center
- group: start
  title: ''
  type: Login
  url: https://uiarc.dev/components/blocks/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://uiarc.dev/docs/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://uiarc.dev/guides/onboarding-flows
- group: auth
  href: https://artifacts.apis.io/uiarc-dev/security/uiarc-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uiarc-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uiarc.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://uiarc.dev/docs/introduction
- group: commercial
  title: ''
  type: Pricing
  url: https://uiarc.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uiarc.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uiarc.dev/privacy
- group: operate
  title: ''
  type: Roadmap
  url: https://uiarc.dev/roadmap
- group: agent
  title: ''
  type: llms.txt
  url: https://uiarc.dev/llms.txt
coverage:
  checked: '2026-11-27'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec is publicly available.
  evidence:
  - status: 200
    url: https://uiarc.dev/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: Arc UI provides a comprehensive React UI component library designed for AI agents to build rich, interactive interfaces. The platform offers over 250 animated components and 130 blocks, covering charts, dashboards, and workflow visualizations. It supports integration via the shadcn CLI and an MCP server, catering to developers building AI-driven applications. Arc UI emphasizes modularity, customization, and performance, enabling rapid UI development for complex AI agent workflows.
image: https://uiarc.dev/opengraph-image.png?e0ab1ba2db881709
layout: provider
modified: '2026-11-27'
name: Arc UI
nav: Providers
network: true
overview: 'Arc UI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, UI, React, Component Library, and AI Agents.


  Arc UI''s developer surface includes CLI, authentication, support, changelog, getting-started guide, documentation, pricing, and 13 more developer resources.'
plans:
- name: Arc UI Plans Pricing
  plan_count: 5
  slug: uiarc-dev-plans-pricing
random_paper: 16
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 18.4
      score: 15.2
      weight: 0.15
    base: 31.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.0
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 64.3
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Arc UI Authentication
  slug: uiarc-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Arc UI Domain Security
  slug: uiarc-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: uiarc-dev
tags:
- Company
- UI
- React
- Component Library
- AI Agents
website: https://uiarc.dev/
---
