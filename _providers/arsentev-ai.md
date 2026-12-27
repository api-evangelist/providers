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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: three_quarters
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Local stdio Model Context Protocol server shipped in the arsguard PyPI package (uvx arsguard mcp). Exposes read-only tools that classify untrusted text (emails, web pages, documents, tool or API outpu
  name: ArsGuard MCP Server
  slug: arsguard-mcp-server
- description: 'Local stdio MCP server and CLI shipped in the contextburn PyPI package (uvx contextburn mcp) that reads local Claude Code transcripts and reports run efficiency: the share of paid tokens that became o'
  name: contextburn MCP Server
  slug: contextburn-mcp-server
artifact_total: 7
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://arsentev.ai/guides/claude-controls-browser
- group: commercial
  href: https://artifacts.apis.io/arsentev-ai/plans/arsentev-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arsentev-ai-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/arsentev-ai/cli/arsentev-ai-cli.yml
  title: ''
  type: CLI
  url: cli/arsentev-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/arsentev-ai/changelog/arsentev-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/arsentev-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/arsentev-ai/conventions/arsentev-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/arsentev-ai-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/arsentev-ai/arsguard/blob/HEAD/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/arsentev-ai/security/arsentev-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/arsentev-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/arsentev-ai/lifecycle/arsentev-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/arsentev-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/arsentev-ai/conformance/arsentev-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arsentev-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/arsentev-ai/llms/arsentev-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arsentev-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/arsentev-ai/mcp/arsentev-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/arsentev-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/arsentev-ai/hosts/arsentev-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/arsentev-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/arsentev-ai/integrations/arsentev-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/arsentev-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/arsentev-ai/vendors/arsentev-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/arsentev-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/arsentev-ai/packages/arsentev-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/arsentev-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/arsentev-ai/packages/arsentev-ai-packages.yml
  title: ''
  type: Packages
  url: packages/arsentev-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/arsentev-ai/security/arsentev-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arsentev-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arsentev.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://arsentev.ai/guides
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/arsentev-ai
- group: company
  title: ''
  type: Blog
  url: https://arsentev.ai/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arsentev.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arsentev.ai/privacy
- group: company
  title: ''
  type: About
  url: https://arsentev.ai/about
- group: learn
  title: ''
  type: TrainingDataSummary
  url: https://arsentev.ai/research/arsguard
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://arsentev.ai/privacy
created: '2026-12-24'
description: 'ARSENTEV.AI is the site and open-source lab of Evgenii Arsentev, MD, PhD, publishing a free Claude Code course, AI agent guides and open models. Its developer-facing product is ArsGuard, an MIT-licensed neural network that detects indirect prompt injections in English, Spanish and Russian text, shipped as a Python library, a command line and a local stdio MCP server (ai.arsentev/arsguard) so agents can screen emails, web pages and tool outputs before acting. It also ships contextburn, a stdio MCP server and CLI reporting coding-agent run efficiency. There is no hosted HTTP API: everything runs locally.'
image: https://arsentev.ai/opengraph-image?5fe4659745d96cd2
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 2 tools listed.
  name: ArsGuard MCP server
  slug: ai-arsentev-arsguard
modified: '2026-12-24'
name: ARSENTEV.AI
nav: Providers
network: true
overview: 'ARSENTEV.AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Security, Prompt Injection, and MCP.


  ARSENTEV.AI''s developer surface includes getting-started guide, CLI, changelog, documentation, engineering blog, and 21 more developer resources.'
plans:
- name: ARSENTEV.AI Plans Pricing
  plan_count: 1
  slug: arsentev-ai-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: ARSENTEV.AI Rate Limits
  slug: arsentev-ai-rate-limits
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.48
      facet: regulatory
      mean: 15.1
      score: 31.6
      weight: 0.15
    base: 26.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.41
  coverage:
    artifact_dirs: 16
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 63.3
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ARSENTEV.AI Domain Security
  slug: arsentev-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ARSENTEV.AI Vulnerability Disclosure
  slug: arsentev-ai-vulnerability-disclosure
  summary_line: contact published
slug: arsentev-ai
tags:
- Company
- Artificial Intelligence
- AI Security
- Prompt Injection
- MCP
- Open Source
- Machine Learning
- AI Agents
website: https://arsentev.ai/
---
