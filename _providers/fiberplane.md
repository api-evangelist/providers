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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: half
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
  score: 5.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.fiberplane.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://fiberplane.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fiberplane.com
- group: start
  title: ''
  type: GettingStarted
  url: https://fp.dev
- group: company
  title: ''
  type: Blog
  url: https://blog.fiberplane.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fiberplane
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/9xHGYRgsFV
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fiberplane.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fiberplane.com/privacy
- group: agent
  href: https://artifacts.apis.io/fiberplane/llms/fiberplane-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fiberplane-llms.txt
- group: build
  href: https://artifacts.apis.io/fiberplane/packages/fiberplane-packages.yml
  title: ''
  type: Packages
  url: packages/fiberplane-packages.yml
- group: build
  href: https://artifacts.apis.io/fiberplane/packages/fiberplane-packages.yml
  title: ''
  type: SDKs
  url: packages/fiberplane-packages.yml
- group: build
  href: https://artifacts.apis.io/fiberplane/cli/fiberplane-cli.yml
  title: ''
  type: CLI
  url: cli/fiberplane-cli.yml
- group: auth
  href: https://artifacts.apis.io/fiberplane/security/fiberplane-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fiberplane-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/fiberplane/terms/fiberplane-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fiberplane-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fiberplane/privacy/fiberplane-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fiberplane-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fiberplane/eligibility/fiberplane-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fiberplane-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fiberplane/ai-preferences/fiberplane-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fiberplane-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fiberplane/data-license/fiberplane-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fiberplane-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fiberplane/claude-code-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fiberplane/bs
created: '2026-07-17'
description: Fiberplane is an Amsterdam-founded developer-tools company, backed by Northzone, building agent-native tooling for the "software factory" era of AI coding agents. Its current lineup centers on fp (fp.dev), a local-first CLI for tracking work when coding with AI agents such as Claude Code; EV, an AI-powered code-review tool that turns diffs into narratives; and DRIFT, an open-source tool that binds specifications to code and lints for drift before stale docs reach production. Fiberplane also maintains a Model Context Protocol (MCP) toolchain — mcp-lite (a small, fetch-first SDK for building MCP servers), an MCP Gateway for intercepting and debugging MCP servers, and a Console for reviewing and evaluating MCP servers. Earlier work includes the Hono-native API Playground/Studio, the HONC.dev stack (create-honc-app), @fiberplane/agents for introspecting Cloudflare Agents SDK apps, and collaborative observability notebooks for incident response. The company ships its libraries on
  npm under the @fiberplane scope and distributes its CLI binaries via a Homebrew tap and an install script.
image: https://avatars.githubusercontent.com/u/61152955?s=200&v=4
layout: provider
modified: '2026-10-06'
name: Fiberplane
nav: Providers
network: true
overview: 'Fiberplane is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Developer Tools, Agents, and MCP.


  Fiberplane''s developer surface includes documentation, getting-started guide, engineering blog, support, CLI, and 16 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 22.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.82
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 50.5
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 21.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fiberplane/fiberplane-2026-07-25T214359.png
security:
- kind: domain-security
  name: Fiberplane Domain Security
  slug: fiberplane-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fiberplane
tags:
- Company
- Enterprise
- Developer Tools
- Agents
- MCP
- Developer Experience
- CLI
- Observability
- TypeScript
- Hono
- AI Coding
website: https://fiberplane.com
---
