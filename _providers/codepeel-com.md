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
  score: 16.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/codepeel-com/plans/codepeel-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/codepeel-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/codepeel-com/cli/codepeel-com-cli.yml
  title: ''
  type: CLI
  url: cli/codepeel-com-cli.yml
- group: agent
  href: https://artifacts.apis.io/codepeel-com/llms/codepeel-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codepeel-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/codepeel-com/well-known/codepeel-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/codepeel-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/codepeel-com/hosts/codepeel-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/codepeel-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/codepeel-com/vendors/codepeel-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/codepeel-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.codepeel.com/terms
- group: auth
  title: ''
  type: Security
  url: https://www.codepeel.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.codepeel.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.codepeel.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.codepeel.com/login
- group: other
  title: ''
  type: Leadership
  url: https://www.codepeel.com/app/team
- group: company
  title: ''
  type: Blog
  url: https://www.codepeel.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.codepeel.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/codepeel-com/security/codepeel-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/codepeel-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/codepeel-com/security/codepeel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codepeel-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.codepeel.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.codepeel.com/docs/mcp
coverage:
  checked: '2026-12-08'
  detail: MCP documentation at https://www.codepeel.com/docs/mcp is a JavaScript‑rendered page with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://www.codepeel.com/docs/mcp
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-08'
description: CodePeel provides AI‑powered code review for pull requests, automatically detecting bugs and security issues and suggesting fixes. It offers a VS Code extension and an MCP server that integrates with Claude Code, Cursor, Cline and other AI agents, supporting both free and paid plans for individuals and teams.
image: https://www.codepeel.com/opengraph-image?caabf8372287a9b6
layout: provider
modified: '2026-12-08'
name: CodePeel
nav: Providers
network: true
overview: 'CodePeel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Code Review, Automation, and Developer Tools.


  CodePeel''s developer surface includes CLI, pricing, engineering blog, getting-started guide, documentation, and 13 more developer resources.'
plans:
- name: CodePeel Plans Pricing
  plan_count: 5
  slug: codepeel-com-plans-pricing
random_paper: 37
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    base: 25.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.22
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 27.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CodePeel Domain Security
  slug: codepeel-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CodePeel Vulnerability Disclosure
  slug: codepeel-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: codepeel-com
tags:
- Company
- Artificial Intelligence
- Code Review
- Automation
- Developer Tools
website: https://www.codepeel.com
---
