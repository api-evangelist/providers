---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 13.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted remote Model Context Protocol server at https://ctxt.io/mcp (Streamable HTTP, no auth) that lets MCP clients create, read and delete auto-expiring ctxt.io pastes through the documented tools cr
  name: Context MCP Server
  slug: ctxt-io-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/ctxt-io/rate-limits/ctxt-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ctxt-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ctxt-io/plans/ctxt-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ctxt-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ctxt-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/ctxt-io/changelog/ctxt-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ctxt-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/ctxt-io/conventions/ctxt-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ctxt-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/ctxt-io/ctxt-agents/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/ctxt-io/security/ctxt-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ctxt-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ctxt-io/authentication/ctxt-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ctxt-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/ctxt-io/lifecycle/ctxt-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ctxt-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ctxt-io/conformance/ctxt-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ctxt-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ctxt-io/llms/ctxt-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ctxt-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/ctxt-io/mcp/ctxt-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ctxt-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/ctxt-io/hosts/ctxt-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ctxt-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/ctxt-io/integrations/ctxt-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ctxt-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/ctxt-io/packages/ctxt-io-packages.yml
  title: ''
  type: SDKs
  url: packages/ctxt-io-packages.yml
- group: build
  href: https://artifacts.apis.io/ctxt-io/packages/ctxt-io-packages.yml
  title: ''
  type: Packages
  url: packages/ctxt-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/ctxt-io/security/ctxt-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ctxt-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ctxt.io/
- group: docs
  title: ''
  type: Documentation
  url: https://ctxt.io/mcp/docs
- group: operate
  title: ''
  type: Support
  url: https://ctxt.io/faq
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ctxt-io
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/ctxt-io/ctxt-agents
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ctxt.io/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ctxt.io/privacy
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/ctxt_io
- group: other
  title: ''
  type: Email
  url: mailto:feedback@ctxt.io
- group: build
  title: ''
  type: ChromeExtension
  url: https://chrome.google.com/webstore/detail/context-ctxtio/hlfidjnfgbdcpajldipflflmmenfnimc
- group: other
  title: ''
  type: FirefoxAddon
  url: https://addons.mozilla.org/en-US/firefox/addon/context-ctxt-io/
- group: commercial
  href: https://artifacts.apis.io/ctxt-io/terms/ctxt-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ctxt-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ctxt-io/privacy/ctxt-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ctxt-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ctxt-io/eligibility/ctxt-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ctxt-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ctxt-io/ai-preferences/ctxt-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ctxt-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ctxt-io/data-license/ctxt-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ctxt-io-data-license.yml
created: '2026-11-04'
description: Context (ctxt.io) is a no-signup, rich-text pastebin for sharing web pages, code snippets and formatted text through auto-expiring links, with lifetimes from 5 minutes to 30 days (Context Pro extends pastes to 30 days and allows deletion). It offers Chrome and Firefox browser extensions and a hosted remote Model Context Protocol (MCP) server at https://ctxt.io/mcp (Streamable HTTP, no account or API key) that lets AI agents such as Claude Code, Codex, Cursor and VS Code turn diffs, logs, snippets and docs into share links and read them back; the client-side plugins and skills are open source in the ctxt-io/ctxt-agents GitHub repository.
image: https://static.ctxt.io/favicon.png
layout: provider
mcp_servers:
- description: Remote MCP server at ctxt.io over streamable HTTP; 3 tools listed.
  name: Context MCP Server
  slug: ctxt
modified: '2026-11-04'
name: Context
nav: Providers
network: true
overview: 'Context is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pastebin, Content Sharing, MCP, and AI Agents.


  Context''s developer surface includes changelog, authentication, documentation, support, and 29 more developer resources.'
plans:
- name: Context Plans Pricing
  plan_count: 2
  slug: ctxt-io-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 2
  name: Context Rate Limits
  slug: ctxt-io-rate-limits
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.04
      facet: regulatory
      mean: 15.1
      score: 28.7
      weight: 0.15
    base: 33.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.59
  coverage:
    artifact_dirs: 24
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.6
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Context Authentication
  slug: ctxt-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Context Domain Security
  slug: ctxt-io-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Context Vulnerability Disclosure
  slug: ctxt-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 1
skills:
- name: share
  slug: ctxt-io-share
  url: https://artifacts.apis.io/ctxt-io/skills/ctxt-io-share.md
slug: ctxt-io
tags:
- Company
- Pastebin
- Content Sharing
- MCP
- AI Agents
- Browser Extension
- Developer Tools
website: https://ctxt.io/
---
