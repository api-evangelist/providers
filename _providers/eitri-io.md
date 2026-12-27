---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
api_count: 0
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/eitri-io/plans/eitri-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eitri-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/eitri-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/eitri-io/cli/eitri-io-cli.yml
  title: ''
  type: CLI
  url: cli/eitri-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/eitri-io/changelog/eitri-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/eitri-io-changelog.yml
- group: agent
  href: https://artifacts.apis.io/eitri-io/mcp/eitri-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/eitri-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/eitri-io/hosts/eitri-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/eitri-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/eitri-io/integrations/eitri-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/eitri-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/eitri-io/vendors/eitri-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/eitri-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/eitri-io/packages/eitri-io-packages.yml
  title: ''
  type: SDKs
  url: packages/eitri-io-packages.yml
- group: build
  href: https://artifacts.apis.io/eitri-io/packages/eitri-io-packages.yml
  title: ''
  type: Packages
  url: packages/eitri-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/eitri-io/security/eitri-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eitri-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eitri.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://eitri.io/plugin
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/SiddhuYen/eitri/blob/main/AGENTS.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SiddhuYen/eitri
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eitri.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://github.com/SiddhuYen/eitri/issues
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://eitri.io/privacy
created: '2026-12-24'
description: 'eitri is a source-available (FSL-1.1-MIT) hardware design toolkit that combines CAD (build123d), wire harnesses, mechanisms, pneumatics, firmware and electronics in one workspace, cross-checking every domain against the others on each build. It runs on the user''s own computer as a CLI and browser editor (eitri-hardware on PyPI) or as a Claude Code plugin that ships local stdio MCP servers and agent skills, listed in the official MCP Registry as io.github.SiddhuYen/eitri. eitri.io hosts no API: its former hosted web app and remote MCP server closed in November 2026.'
image: https://eitri.io/assets/mark.svg
layout: provider
mcp_servers:
- description: MCP server; 36 tools listed.
  name: io.github.SiddhuYen/eitri
  slug: io-github-siddhuyen-eitri
modified: '2026-12-25'
name: eitri
nav: Providers
network: true
overview: 'eitri is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CAD, Hardware Design, MCP, and Claude Code Plugin.


  eitri''s developer surface includes CLI, changelog, getting-started guide, documentation, support, and 13 more developer resources.'
plans:
- name: eitri Plans Pricing
  plan_count: 1
  slug: eitri-io-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 22.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.17
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 48.3
    operational_transparency: 19.0
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: eitri Domain Security
  slug: eitri-io-domain-security
  summary_line: TLSv1.3
skill_count: 8
skills:
- name: cad
  slug: eitri-io-cad
  url: https://artifacts.apis.io/eitri-io/skills/eitri-io-cad.md
- name: combined
  slug: eitri-io-combined
  url: https://artifacts.apis.io/eitri-io/skills/eitri-io-combined.md
- name: design
  slug: eitri-io-design
  url: https://artifacts.apis.io/eitri-io/skills/eitri-io-design.md
- name: electronics
  slug: eitri-io-electronics
  url: https://artifacts.apis.io/eitri-io/skills/eitri-io-electronics.md
- name: firmware
  slug: eitri-io-firmware
  url: https://artifacts.apis.io/eitri-io/skills/eitri-io-firmware.md
- name: motion
  slug: eitri-io-motion
  url: https://artifacts.apis.io/eitri-io/skills/eitri-io-motion.md
- name: pneumatics
  slug: eitri-io-pneumatics
  url: https://artifacts.apis.io/eitri-io/skills/eitri-io-pneumatics.md
- name: wires
  slug: eitri-io-wires
  url: https://artifacts.apis.io/eitri-io/skills/eitri-io-wires.md
slug: eitri-io
tags:
- Company
- CAD
- Hardware Design
- MCP
- Claude Code Plugin
- Electronics
- Firmware
- Developer Tools
website: https://eitri.io/
---
