---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: JavaScript library, CLI and local stdio MCP server for converting colors between color spaces, checking gamut membership, producing CSS Color 4 strings, and exporting .cube LUTs, ICC profiles, OpenCol
  name: color-space
  slug: color-space
artifact_total: 5
common:
- group: build
  href: https://artifacts.apis.io/color-space-io/integrations/color-space-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/color-space-io-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/color-space-io/plans/color-space-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/color-space-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/color-space-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/color-space-io/cli/color-space-io-cli.yml
  title: ''
  type: CLI
  url: cli/color-space-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/color-space-io/changelog/color-space-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/color-space-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/color-space-io/conventions/color-space-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/color-space-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/color-space-io/lifecycle/color-space-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/color-space-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/color-space-io/conformance/color-space-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/color-space-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/color-space-io/llms/color-space-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/color-space-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/color-space-io/mcp/color-space-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/color-space-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/color-space-io/hosts/color-space-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/color-space-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/color-space-io/vendors/color-space-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/color-space-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/color-space-io/packages/color-space-io-packages.yml
  title: ''
  type: SDKs
  url: packages/color-space-io-packages.yml
- group: build
  href: https://artifacts.apis.io/color-space-io/packages/color-space-io-packages.yml
  title: ''
  type: Packages
  url: packages/color-space-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/color-space-io/security/color-space-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/color-space-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://color-space.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/colorjs
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/colorjs/color-space
- group: operate
  title: ''
  type: Support
  url: https://github.com/colorjs/color-space/issues
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/colorjs/color-space/releases
- group: commercial
  title: ''
  type: License
  url: https://github.com/colorjs/color-space/blob/master/license.md
created: '2026-12-24'
description: color-space is an open-source, public-domain (CC0) JavaScript library from the colorjs project, maintained by Dmitry Ivanov, that converts colors between a large catalog of color spaces (sRGB, Display P3, Rec. 2020, OKLCH, CIELAB, CAM16, HCT, ICtCp, camera log encodings, print and appearance models), each pinned to a cited reference value. It ships a zero-dependency npm package with a CLI, WASM and GPU shader builds, .cube LUT, ICC and OpenColorIO export, a language-neutral data.json registry, and a local stdio MCP server (npx -y color-space mcp) listed in the official MCP registry. color-space.io is its interactive atlas of color spaces with converter, formulas and 3D gamut charts. There is no hosted HTTP API.
image: https://color-space.io/img/og.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 9 tools listed.
  name: color-space MCP server
  slug: io-github-colorjs-color-space
modified: '2026-12-24'
name: color-space
nav: Providers
network: true
overview: 'color-space is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Color, Color Science, JavaScript, Open Source, and MCP.


  color-space''s developer surface includes CLI, changelog, documentation, support, and 17 more developer resources.'
plans:
- name: color-space Plans Pricing
  plan_count: 1
  slug: color-space-io-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 15.1
      score: 4.6
      weight: 0.15
    base: 21.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.25
  coverage:
    artifact_dirs: 16
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 63.3
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: color-space Domain Security
  slug: color-space-io-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: color-space
  slug: color-space-io-color-space
  url: https://artifacts.apis.io/color-space-io/skills/color-space-io-color-space.md
slug: color-space-io
tags:
- Color
- Color Science
- JavaScript
- Open Source
- MCP
- CSS
- Developer Tools
website: https://color-space.io/
---
