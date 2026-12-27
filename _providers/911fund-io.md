---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://skills.911fund.io/api/v1
  baseurl_source: declared
  description: Public, unauthenticated read-only JSON API for querying the Skill of Skills directory of AI coding skills, plugins and MCP servers - paginated and sorted tool listings, single-tool quality and risk pr
  name: Skill of Skills Directory API
  slug: skill-of-skills-directory-api
- description: Remote Streamable HTTP MCP server (no auth) that lets agents search the directory quality-first, fetch full skill profiles with risk assessment, compare tools, browse curated collections and read a k-
  name: Skill of Skills MCP Server
  slug: skill-of-skills-mcp-server
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/911fund-io/plans/911fund-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/911fund-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/911fund-io/rules/911fund-io-rules.yml
  title: ''
  type: Spectral
  url: rules/911fund-io-rules.yml
- group: design
  href: https://artifacts.apis.io/911fund-io/vocabulary/911fund-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/911fund-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/911fund-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/911fund-io/changelog/911fund-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/911fund-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/911fund-io/conventions/911fund-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/911fund-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/the911fund/skill-of-skills/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/911fund-io/security/911fund-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/911fund-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/911fund-io/authentication/911fund-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/911fund-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/911fund-io/lifecycle/911fund-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/911fund-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/911fund-io/conformance/911fund-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/911fund-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/911fund-io/llms/911fund-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/911fund-io-llms.txt
- group: build
  href: https://artifacts.apis.io/911fund-io/mcp/911fund-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/911fund-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/911fund-io/mcp/911fund-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/911fund-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/911fund-io/hosts/911fund-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/911fund-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/911fund-io/vendors/911fund-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/911fund-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/911fund-io/security/911fund-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/911fund-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skills.911fund.io/
- group: docs
  title: ''
  type: Documentation
  url: https://skills.911fund.io/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/the911fund
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/the911fund/skill-of-skills
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skills.911fund.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skills.911fund.io/privacy
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Fund911
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://skills.911fund.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://skills.911fund.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://skills.911fund.io/privacy
created: '2026-12-24'
description: Skill of Skills is a quality-ranked directory of AI coding skills, plugins and MCP servers across Claude Code, Cursor, Codex, Windsurf, Cline and n8n, operated by 911fund (911fund.io). Entries are discovered from GitHub, scored on structural quality signals, risk-assessed and, where possible, checked in a fresh sandbox for a "Verified working" badge. The directory is exposed through a public, unauthenticated read-only JSON API under /api/v1, an official MCP Registry-shaped sub-registry, and a remote Streamable HTTP MCP server listed in the official MCP Registry as io.911fund.skills/directory.
image: https://911fund.io/images/og-midnight-run.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at skills.911fund.io over streamable HTTP; 6 tools listed.
  name: Skill of Skills MCP Server
  slug: skill-of-skills
modified: '2026-12-24'
name: Skill of Skills
nav: Providers
network: true
overview: 'Skill of Skills is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Directory API, and 1 more. Tagged areas include Company, AI Agents, Agent Skills, MCP, and Developer Tools.


  The Skill of Skills catalog on APIs.io includes 1 Spectral governance ruleset.


  Skill of Skills'' developer surface includes changelog, authentication, documentation, and 24 more developer resources.'
plans:
- name: Skill of Skills Plans Pricing
  plan_count: 1
  slug: 911fund-io-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Skill of Skills Rate Limits
  slug: 911fund-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Skill of Skills API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: 911fund-io-rules
score:
  band: thin
  composite: 32.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.03
      facet: regulatory
      mean: 15.1
      score: 42.0
      weight: 0.15
    base: 28.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.28
  coverage:
    artifact_dirs: 20
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 22.7
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Skill of Skills Authentication
  slug: 911fund-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Skill of Skills Domain Security
  slug: 911fund-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Skill of Skills Vulnerability Disclosure
  slug: 911fund-io-vulnerability-disclosure
  summary_line: disclosure policy published
skill_count: 2
skills:
- name: 911fund-io-directory-pulse
  slug: 911fund-io-directory-pulse
  url: https://artifacts.apis.io/911fund-io/skills/911fund-io-directory-pulse.md
- name: 911fund-io-find-best-skill
  slug: 911fund-io-find-best-skill
  url: https://artifacts.apis.io/911fund-io/skills/911fund-io-find-best-skill.md
slug: 911fund-io
tags:
- Company
- AI Agents
- Agent Skills
- MCP
- Developer Tools
- Directory
- Claude Code
website: https://skills.911fund.io/
---
