---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Skill.md Agentic Access
  operation_count: 4
  slug: skillmd-com-agentic-access
  summary_line: 4 operations
api_count: 3
apis:
- description: The Health API from Skill.md, for health.
  name: Skill.md Health API
  slug: skillmd-com-health-api
- description: The Search API from Skill.md, for search.
  name: Skill.md Search API
  slug: skillmd-com-search-api
- description: The Skills API from Skill.md, for skills.
  name: Skill.md Skills API
  slug: skillmd-com-skills-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/skillmd-com/agentic-access/skillmd-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/skillmd-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/skillmd-com/plans/skillmd-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skillmd-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/skillmd-com/rules/skillmd-com-rules.yml
  title: ''
  type: Spectral
  url: rules/skillmd-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/skillmd-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/skillmd-com/cli/skillmd-com-cli.yml
  title: ''
  type: CLI
  url: cli/skillmd-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/skillmd-com/changelog/skillmd-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/skillmd-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/skillmd-com/conventions/skillmd-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skillmd-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/skillmd-com/authentication/skillmd-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skillmd-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/skillmd-com/lifecycle/skillmd-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/skillmd-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skillmd-com/lifecycle/skillmd-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/skillmd-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skillmd-com/errors/skillmd-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/skillmd-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/skillmd-com/conformance/skillmd-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skillmd-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/skillmd-com/overlays/skillmd-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/skillmd-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/skillmd-com/llms/skillmd-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skillmd-com-llms.txt
- group: build
  href: https://artifacts.apis.io/skillmd-com/mcp/skillmd-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/skillmd-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/skillmd-com/well-known/skillmd-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skillmd-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/skillmd-com/hosts/skillmd-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skillmd-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/skillmd-com/integrations/skillmd-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/skillmd-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/skillmd-com/vendors/skillmd-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skillmd-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/skillmd-com/packages/skillmd-com-packages.yml
  title: ''
  type: SDKs
  url: packages/skillmd-com-packages.yml
- group: build
  href: https://artifacts.apis.io/skillmd-com/packages/skillmd-com-packages.yml
  title: ''
  type: Packages
  url: packages/skillmd-com-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://skillmd.com/skills/coreyhaines31/signup
- group: auth
  title: ''
  type: Security
  url: https://skillmd.com/category/security
- group: commercial
  title: ''
  type: Pricing
  url: https://skillmd.com/skills/coreyhaines31/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://skillmd.com/skills/phuryn/release-notes
- group: auth
  href: https://artifacts.apis.io/skillmd-com/security/skillmd-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skillmd-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skillmd.com/
- group: docs
  title: ''
  type: Documentation
  url: https://skillmd.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://skillmd.com/docs/getting-started
- group: build
  title: ''
  type: CLI
  url: https://skillmd.com/docs/cli
- group: agent
  title: ''
  type: MCPServer
  url: https://skillmd.com/docs/mcp
- group: agent
  title: ''
  type: LLMsTxt
  url: https://skillmd.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://skillmd.com/blog
- group: company
  title: ''
  type: BlogFeed
  url: https://skillmd.com/blog/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/skillmds
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/skillmds/skillmd
- group: company
  title: ''
  type: About
  url: https://skillmd.com/about
- group: operate
  title: ''
  type: Support
  url: https://skillmd.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skillmd.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skillmd.com/privacy
created: '2026-11-30'
description: 'Skill.md (also styled SkillMD, skillmd.com) is a free, open library and registry of AI Agent Skills: SKILL.md files (YAML frontmatter plus Markdown instructions) that teach agents such as Claude Code, Cursor, Codex and dozens of others to do specific tasks. Skills are indexed from official publishers and the community, pass an automated safety review before listing, and can be installed with the get-skill CLI, through a hosted MCP server, or fetched over a public JSON search API at api.skillmd.com with an llms.txt map of the registry.'
image: https://skillmd.com/skillmd-banner.jpg
layout: provider
mcp_servers:
- description: ''
  name: Skill.md MCP Server
  slug: mcp
modified: '2026-11-30'
name: Skill.md
nav: Providers
network: true
overview: 'Skill.md is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Health API, Search API, and Skills API. Tagged areas include Company, Agent Skills, AI Agents, Registry, and MCP.


  The Skill.md catalog on APIs.io includes 1 Spectral governance ruleset.


  Skill.md''s developer surface includes CLI, changelog, authentication, signup flow, pricing, documentation, getting-started guide, and 33 more developer resources.'
plans:
- name: Skill.md Plans Pricing
  plan_count: 1
  slug: skillmd-com-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Skill.md Rate Limits
  slug: skillmd-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Skill.md API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: skillmd-com-rules
score:
  band: developing
  composite: 46.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 45.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.68
  coverage:
    artifact_dirs: 24
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 28.6
    developer_ergonomics: 57.6
    discoverability: 90.0
    operational_transparency: 35.7
  previous_composite: 46.7
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Skill.md Authentication
  slug: skillmd-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Skill.md Domain Security
  slug: skillmd-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 2
skills:
- name: browse-skills
  slug: skillmd-com-browse-skills
  url: https://artifacts.apis.io/skillmd-com/skills/skillmd-com-browse-skills.md
- name: find-and-fetch-skill
  slug: skillmd-com-find-and-fetch-skill
  url: https://artifacts.apis.io/skillmd-com/skills/skillmd-com-find-and-fetch-skill.md
slug: skillmd-com
tags:
- Company
- Agent Skills
- AI Agents
- Registry
- MCP
- Developer Tools
- Claude Code
website: https://skillmd.com/
---
