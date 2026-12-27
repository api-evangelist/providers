---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Streamable HTTP MCP server for Google Ads management: reads connected Google Ads accounts, benchmarks them against pooled cross-account evidence, runs issue checks, predicts change outcomes and'
  name: AdTAO MCP Server
  slug: adtao-mcp-server
artifact_total: 18
common:
- group: operate
  href: https://artifacts.apis.io/adtao-io/rate-limits/adtao-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/adtao-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/adtao-io/plans/adtao-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adtao-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/adtao-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/adtao-io/changelog/adtao-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/adtao-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/adtao-io/conventions/adtao-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/adtao-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/adtao-io/authentication/adtao-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adtao-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/adtao-io/scopes/adtao-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/adtao-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/adtao-io/lifecycle/adtao-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/adtao-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/adtao-io/conformance/adtao-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adtao-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/adtao-io/llms/adtao-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adtao-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/adtao-io/mcp/adtao-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/adtao-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/adtao-io/well-known/adtao-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adtao-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/adtao-io/hosts/adtao-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/adtao-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/adtao-io/integrations/adtao-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/adtao-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/adtao-io/vendors/adtao-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/adtao-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/adtao-io/packages/adtao-io-packages.yml
  title: ''
  type: SDKs
  url: packages/adtao-io-packages.yml
- group: build
  href: https://artifacts.apis.io/adtao-io/packages/adtao-io-packages.yml
  title: ''
  type: Packages
  url: packages/adtao-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://adtao.io/
- group: auth
  href: https://artifacts.apis.io/adtao-io/security/adtao-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adtao-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://adtao.io/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://adtao.io/mcp/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://adtao.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.adtao.io/
- group: start
  title: ''
  type: SignUp
  url: https://app.adtao.io/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://adtao.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adtao.io/legal/privacy
- group: operate
  title: ''
  type: Contact
  url: https://adtao.io/contact
- group: company
  title: ''
  type: About
  url: https://adtao.io/about
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/adtaoai
- group: operate
  title: ''
  type: ChangeLog
  url: https://adtao.io/mcp/changelog
- group: company
  title: ''
  type: Twitter
  url: https://x.com/adtao_ppcrebel
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://adtao.io/legal/privacy
created: '2026-12-24'
description: AdTAO is a decision layer for AI-managed Google Ads, built by Omnisystems LLC. It pools anonymised signal across a large corpus of connected advertiser accounts and exposes it through a remote Model Context Protocol server, so AI agents in Claude, Claude Code or Cursor can benchmark an account against comparable advertisers, find wasted spend in search terms and placements, predict the effect of a change from real before-and-after outcomes, and stage changes that only run after a signed-in person approves them with a one-time code. Its prediction engine is scored by the Bittensor subnet SN21.
image: https://adtao.io/i/adtao.png
layout: provider
mcp_servers:
- description: 'Remote Streamable HTTP MCP server for Google Ads: reads connected Google Ads accounts, benchmarks them against pooled cross-account data, and stages changes that only run after a signed-in person appr'
  name: AdTAO MCP
  slug: adtao-mcp
modified: '2026-12-24'
name: AdTAO
nav: Providers
network: true
overview: 'AdTAO is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Google Ads, PPC, and MCP.


  AdTAO''s developer surface includes changelog, authentication, documentation, getting-started guide, pricing, signup flow, and 26 more developer resources.'
plans:
- name: AdTAO Plans Pricing
  plan_count: 5
  slug: adtao-io-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 8
  name: AdTAO Rate Limits
  slug: adtao-io-rate-limits
scopes:
- name: AdTAO Scopes
  scope_count: 2
  slug: adtao-io-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 15.1
      score: 31.7
      weight: 0.15
    base: 37.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.0
  coverage:
    artifact_dirs: 18
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 47.6
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AdTAO Authentication
  slug: adtao-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: AdTAO Domain Security
  slug: adtao-io-domain-security
  summary_line: TLSv1.3
skill_count: 11
skills:
- name: adtao-author-skill
  slug: adtao-io-author-skill
  url: https://artifacts.apis.io/adtao-io/skills/adtao-io-author-skill.md
- name: adtao-client-report
  slug: adtao-io-client-report-skill
  url: https://artifacts.apis.io/adtao-io/skills/adtao-io-client-report-skill.md
- name: adtao-competitors
  slug: adtao-io-competitors-skill
  url: https://artifacts.apis.io/adtao-io/skills/adtao-io-competitors-skill.md
- name: adtao-launch
  slug: adtao-io-launch-skill
  url: https://artifacts.apis.io/adtao-io/skills/adtao-io-launch-skill.md
- name: adtao-pmax-guard
  slug: adtao-io-pmax-guard-skill
  url: https://artifacts.apis.io/adtao-io/skills/adtao-io-pmax-guard-skill.md
- name: adtao
  slug: adtao-io-router-skill
  url: https://artifacts.apis.io/adtao-io/skills/adtao-io-router-skill.md
- name: adtao-setup
  slug: adtao-io-setup-skill
  url: https://artifacts.apis.io/adtao-io/skills/adtao-io-setup-skill.md
- name: adtao-strategy
  slug: adtao-io-strategy-skill
  url: https://artifacts.apis.io/adtao-io/skills/adtao-io-strategy-skill.md
- name: adtao-tracking-truth
  slug: adtao-io-tracking-truth-skill
  url: https://artifacts.apis.io/adtao-io/skills/adtao-io-tracking-truth-skill.md
- name: adtao-upgrade-skill
  slug: adtao-io-upgrade-skill
  url: https://artifacts.apis.io/adtao-io/skills/adtao-io-upgrade-skill.md
- name: adtao-waste-hunter
  slug: adtao-io-waste-hunter-skill
  url: https://artifacts.apis.io/adtao-io/skills/adtao-io-waste-hunter-skill.md
slug: adtao-io
tags:
- Company
- Advertising
- Google Ads
- PPC
- MCP
- AI Agents
- Marketing
website: https://adtao.io/
---
