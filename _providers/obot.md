---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://obot.ai/blog/feed/
- group: auth
  href: https://artifacts.apis.io/obot/security/obot-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/obot-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/obot-platform/obot/security/advisories
- group: auth
  href: https://artifacts.apis.io/obot/security/obot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/obot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://obot.ai/
- group: start
  title: ''
  type: Portal
  url: https://docs.obot.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.obot.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.obot.ai/installation/overview/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/obot-platform
- group: company
  title: ''
  type: Blog
  url: https://obot.ai/blog/
- group: operate
  title: ''
  type: Support
  url: https://obot.ai/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://obot.ai/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://obot.ai/privacy-policy/
- group: build
  href: https://artifacts.apis.io/obot/packages/obot-packages.yml
  title: ''
  type: Packages
  url: packages/obot-packages.yml
- group: build
  href: https://artifacts.apis.io/obot/packages/obot-packages.yml
  title: ''
  type: SDKs
  url: packages/obot-packages.yml
- group: auth
  href: https://artifacts.apis.io/obot/authentication/obot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/obot-authentication.yml
- group: build
  href: https://artifacts.apis.io/obot/cli/obot-cli.yml
  title: ''
  type: CLI
  url: cli/obot-cli.yml
- group: agent
  href: https://artifacts.apis.io/obot/mcp/obot-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/obot-mcp.yml
- group: agent
  href: https://artifacts.apis.io/obot/llms/obot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/obot-llms.txt
- group: design
  href: https://artifacts.apis.io/obot/conformance/obot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/obot-conformance.yml
- group: design
  href: https://artifacts.apis.io/obot/lifecycle/obot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/obot-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/obot/changelog/obot-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/obot-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/obot/terms/obot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/obot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/obot/privacy/obot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/obot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/obot/eligibility/obot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/obot-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/obot/ai-preferences/obot-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/obot-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/obot/data-license/obot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/obot-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/obot-platform/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/obot-platform/mcp-catalog
created: '2026-07-17'
description: Obot AI (formerly Acorn Labs) builds an open-source MCP Gateway and platform that gives organizations a central control point for Model Context Protocol (MCP) servers and AI agent Skills. Obot lets teams host local, remote, and multi-tenant MCP servers, publish an internal MCP catalog/registry, enforce OAuth-based access control and policy, and capture audit logs across every agent integration. It ships a built-in chat client with multi-model support, an enterprise edition with Okta and Microsoft Entra identity, and the companion Nanobot framework for building standalone MCP hosts. Written in Go and MIT-licensed, Obot self-hosts on Docker or Kubernetes.
image: https://obot.ai/wp-content/uploads/2026/05/obot_linkedin_01-1500x396-2.png
layout: provider
mcp_servers:
- description: Obot is itself an MCP Gateway / platform — its core product is the hosting, cataloguing, and governance of Model Context Protocol servers. Rather than a single hosted MCP endpoint, Obot provides an MC
  name: Obot MCP Server
  slug: obot-mcp-yml
modified: '2026-10-06'
name: Obot
nav: Providers
network: true
overview: 'Obot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Agents, MCP Gateway, and Open Source.


  Obot''s developer surface includes developer portal, documentation, getting-started guide, engineering blog, support, authentication, CLI, and 22 more developer resources.'
random_paper: 36
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 32.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.27
  coverage:
    artifact_dirs: 19
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 71.4
    discoverability: 55.0
    operational_transparency: 28.6
  previous_composite: 34.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/obot/obot-2026-08-07T185908.png
security:
- kind: authentication
  name: Obot Authentication
  slug: obot-authentication
  summary_line: oauth2/openIdConnect · 0 schemes
- kind: domain-security
  name: Obot Domain Security
  slug: obot-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Obot Vulnerability Disclosure
  slug: obot-vulnerability-disclosure
  summary_line: disclosure policy published
slug: obot
tags:
- Company
- MCP
- AI Agents
- MCP Gateway
- Open Source
- Agent Governance
- Access Control
- Developer Tools
website: https://obot.ai/
---
