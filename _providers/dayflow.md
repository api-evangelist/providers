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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: full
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
    mcp_server: documented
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
  score: 12.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Local assistant connection bundled with the Dayflow macOS app (Settings -> MCP / CLI). Connected assistants such as Codex and Claude Code can read the Dayflow timeline, activity details, daily documen
  name: Dayflow MCP / CLI Integration
  slug: dayflow-mcp-cli-integration
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/dayflow/plans/dayflow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dayflow-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/dayflow/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/dayflow/cli/dayflow-cli.yml
  title: ''
  type: CLI
  url: cli/dayflow-cli.yml
- group: operate
  href: https://artifacts.apis.io/dayflow/changelog/dayflow-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dayflow-changelog.yml
- group: design
  href: https://artifacts.apis.io/dayflow/conventions/dayflow-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dayflow-conventions.yml
- group: design
  href: https://artifacts.apis.io/dayflow/lifecycle/dayflow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dayflow-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dayflow/conformance/dayflow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dayflow-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dayflow/llms/dayflow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dayflow-llms.txt
- group: agent
  href: https://artifacts.apis.io/dayflow/mcp/dayflow-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dayflow-mcp.yml
- group: other
  href: https://artifacts.apis.io/dayflow/hosts/dayflow-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dayflow-hosts.yml
- group: build
  href: https://artifacts.apis.io/dayflow/integrations/dayflow-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dayflow-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dayflow/vendors/dayflow-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dayflow-vendors.yml
- group: build
  href: https://artifacts.apis.io/dayflow/packages/dayflow-packages.yml
  title: ''
  type: SDKs
  url: packages/dayflow-packages.yml
- group: build
  href: https://artifacts.apis.io/dayflow/packages/dayflow-packages.yml
  title: ''
  type: Packages
  url: packages/dayflow-packages.yml
- group: auth
  href: https://artifacts.apis.io/dayflow/security/dayflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dayflow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dayflow.so/
- group: docs
  title: ''
  type: Documentation
  url: https://www.dayflow.so/integrations/
- group: company
  title: ''
  type: Blog
  url: https://www.dayflow.so/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dayflow.so/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dayflow.so/privacy/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/JerryZLiu/Dayflow
- group: company
  title: ''
  type: Careers
  url: https://www.dayflow.so/careers/
- group: operate
  title: ''
  type: Support
  url: mailto:support@dayflow.so
created: '2026-12-15'
description: Dayflow is a free, open-source automatic time tracker for Mac built by Teleport Labs Inc (a Y Combinator-backed company). It records your screen locally and uses local or optional cloud AI to turn that recording into a readable timeline of your day, keeping full recordings on the device. Dayflow offers a free tier and a paid plan, and can be connected to AI coding assistants such as Codex and Claude Code through its MCP / CLI integration settings.
image: https://www.dayflow.so/images/og-image-v2.png
layout: provider
mcp_servers:
- description: Local MCP server bundled inside the Dayflow macOS app (Dayflow.app/Contents/Helpers/dayflow, started as "dayflow mcp"). The Dayflow Codex/Claude plugin launches it over stdio via plugins/dayflow/bin/d
  name: Dayflow MCP Server
  slug: dayflow-mcp-server
modified: '2026-12-15'
name: Dayflow
nav: Providers
network: true
overview: 'Dayflow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Time Tracking, Productivity, macOS, and Open Source.


  Dayflow''s developer surface includes CLI, changelog, documentation, engineering blog, pricing, support, and 17 more developer resources.'
plans:
- name: Dayflow Plans Pricing
  plan_count: 3
  slug: dayflow-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Dayflow Rate Limits
  slug: dayflow-rate-limits
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    base: 27.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.5
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.6
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 63.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.9
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dayflow Domain Security
  slug: dayflow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: onboarding
  slug: dayflow-onboarding
  url: https://artifacts.apis.io/dayflow/skills/dayflow-onboarding.md
- name: standup
  slug: dayflow-standup
  url: https://artifacts.apis.io/dayflow/skills/dayflow-standup.md
- name: dayflow
  slug: dayflow-timeline
  url: https://artifacts.apis.io/dayflow/skills/dayflow-timeline.md
- name: dayflow-weekly-review
  slug: dayflow-weekly-review
  url: https://artifacts.apis.io/dayflow/skills/dayflow-weekly-review.md
slug: dayflow
tags:
- Company
- Time Tracking
- Productivity
- macOS
- Open Source
- Artificial Intelligence
- MCP
website: https://www.dayflow.so/
---
