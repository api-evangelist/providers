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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: three_quarters
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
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
  score: 12.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 12
common:
- group: start
  title: ''
  type: Login
  url: https://bestax.io/templates/login
- group: agent
  href: https://artifacts.apis.io/bestax-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bestax-io/components/bestax-io-components.yml
  title: ''
  type: Components
  url: components/bestax-io-components.yml
- group: build
  href: https://artifacts.apis.io/bestax-io/cli/bestax-io-cli.yml
  title: ''
  type: CLI
  url: cli/bestax-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/bestax-io/changelog/bestax-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bestax-io-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://bestax.io/docs/guides/security
- group: operate
  href: https://artifacts.apis.io/bestax-io/lifecycle/bestax-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/bestax-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bestax-io/lifecycle/bestax-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bestax-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bestax-io/conformance/bestax-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bestax-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bestax-io/llms/bestax-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bestax-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/bestax-io/mcp/bestax-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bestax-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/bestax-io/well-known/bestax-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bestax-io-security.txt
- group: agent
  href: https://artifacts.apis.io/bestax-io/well-known/bestax-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bestax-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/bestax-io/hosts/bestax-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bestax-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/bestax-io/integrations/bestax-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/bestax-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bestax-io/vendors/bestax-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/bestax-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/bestax-io/packages/bestax-io-packages.yml
  title: ''
  type: SDKs
  url: packages/bestax-io-packages.yml
- group: build
  href: https://artifacts.apis.io/bestax-io/packages/bestax-io-packages.yml
  title: ''
  type: Packages
  url: packages/bestax-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/bestax-io/security/bestax-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bestax-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bestax-io/security/bestax-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bestax-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bestax.io/
- group: docs
  title: ''
  type: Documentation
  url: https://bestax.io/docs/intro
- group: start
  title: ''
  type: GettingStarted
  url: https://bestax.io/docs/guides/intro
- group: company
  title: ''
  type: Blog
  url: https://bestax.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/allxsmith
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/allxsmith/bestax
- group: operate
  title: ''
  type: Support
  url: https://github.com/allxsmith/bestax/issues
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/allxsmith/bestax/releases
- group: design
  title: ''
  type: AccessibilityConformance
  url: https://bestax.io/docs/guides/accessibility/conformance-report
- group: operate
  title: ''
  type: SupportLifetime
  url: https://github.com/allxsmith/bestax/blob/main/SECURITY.md
created: '2026-12-24'
description: 'Bestax is an open-source (MIT) React component library for the Bulma v1 CSS framework, published to npm as @allxsmith/bestax-bulma alongside charts, forms and AI-interface kits, an ESLint plugin, the create-bestax scaffolder and the bestax-migrate codemod CLI. It is built for coding agents as well as people: it ships LLM-optimized docs (llms.txt), drop-in Agent Skills, and bestax-mcp, a local stdio MCP server that serves component props, examples, CSS variables and skills offline. Bestax does not operate a hosted HTTP API.'
image: https://bestax.io/img/bestax-social-card.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 10 tools listed.
  name: Bestax MCP Server
  slug: io-github-allxsmith-bestax-mcp
modified: '2026-12-24'
name: Bestax
nav: Providers
network: true
overview: 'Bestax is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, React, Bulma, UI Components, and Open Source.


  Bestax''s developer surface includes CLI, changelog, documentation, getting-started guide, engineering blog, support, and 24 more developer resources.'
plans:
- name: Bestax Plans Pricing
  plan_count: 0
  slug: bestax-io-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Bestax Rate Limits
  slug: bestax-io-rate-limits
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 25.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.23
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 65.0
    operational_transparency: 35.7
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bestax Domain Security
  slug: bestax-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Bestax Vulnerability Disclosure
  slug: bestax-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 7
skills:
- name: bestax-custom-component
  slug: bestax-custom-component
  url: https://artifacts.apis.io/bestax-io/skills/bestax-custom-component.md
- name: bestax-form
  slug: bestax-form
  url: https://artifacts.apis.io/bestax-io/skills/bestax-form.md
- name: bestax-icons
  slug: bestax-icons
  url: https://artifacts.apis.io/bestax-io/skills/bestax-icons.md
- name: bestax-layout-scaffold
  slug: bestax-layout-scaffold
  url: https://artifacts.apis.io/bestax-io/skills/bestax-layout-scaffold.md
- name: bestax-migrate
  slug: bestax-migrate
  url: https://artifacts.apis.io/bestax-io/skills/bestax-migrate.md
- name: bestax-optimize
  slug: bestax-optimize
  url: https://artifacts.apis.io/bestax-io/skills/bestax-optimize.md
- name: bestax-theming
  slug: bestax-theming
  url: https://artifacts.apis.io/bestax-io/skills/bestax-theming.md
slug: bestax-io
tags:
- Company
- React
- Bulma
- UI Components
- Open Source
- MCP
- Agent Skills
- Developer Tools
- JavaScript
website: https://bestax.io/
---
