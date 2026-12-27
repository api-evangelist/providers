---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'A local Model Context Protocol server (complydoc mcp) that runs over stdio on the user''s machine and lets an assistant list, search, check and open documents from chosen folders with personal details '
  name: complydoc MCP Server
  slug: complydoc-mcp-server
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/complydoc-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/complydoc-io/cli/complydoc-io-cli.yml
  title: ''
  type: CLI
  url: cli/complydoc-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/complydoc-io/changelog/complydoc-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/complydoc-io-changelog.yml
- group: auth
  href: https://artifacts.apis.io/complydoc-io/security/complydoc-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/complydoc-io-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://complydoc.io/docs/explanation/versioning
- group: design
  href: https://artifacts.apis.io/complydoc-io/lifecycle/complydoc-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/complydoc-io-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/complydoc-io/mcp/complydoc-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/complydoc-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/complydoc-io/hosts/complydoc-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/complydoc-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/complydoc-io/integrations/complydoc-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/complydoc-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/complydoc-io/vendors/complydoc-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/complydoc-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/complydoc-io/packages/complydoc-io-packages.yml
  title: ''
  type: SDKs
  url: packages/complydoc-io-packages.yml
- group: build
  href: https://artifacts.apis.io/complydoc-io/packages/complydoc-io-packages.yml
  title: ''
  type: Packages
  url: packages/complydoc-io-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://github.com/complydoc/playground
- group: company
  title: ''
  type: Website
  url: https://complydoc.io/
- group: docs
  title: ''
  type: Documentation
  url: https://complydoc.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://complydoc.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://complydoc.io/docs/reference/api/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/complydoc
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/complydoc/complydoc
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/complydoc/complydoc/blob/main/CHANGELOG.md
- group: auth
  title: ''
  type: Security
  url: https://complydoc.io/security/
- group: operate
  title: ''
  type: Support
  url: https://github.com/complydoc/complydoc/discussions
- group: learn
  title: ''
  type: TrainingDataSummary
  url: https://complydoc.io/docs/guides/veil-mini
- group: auth
  href: https://artifacts.apis.io/complydoc-io/security/complydoc-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/complydoc-io-domain-security.yml
created: '2026-12-24'
description: 'complydoc is an open-source (MIT) Python library, command line tool and local MCP server for document loading in AI pipelines: it routes each page to the cheapest reader that keeps it, masks personal and financial identifiers, removes hidden or prompt-injection text, and traces every loading, splitting and embedding step into an inspectable report. It runs entirely on the user''s machine with no account or API key, ships a container image, a GitHub Action and a Java port (complydoc4j), and powers Veil, a macOS privacy app built on its local Veil models. There is no hosted HTTP API.'
image: https://complydoc.io/og.png
layout: provider
mcp_servers:
- description: Open documents with personal details masked and hidden instructions taken out, on your machine.
  name: complydoc MCP Server
  slug: io-github-complydoc-complydoc
modified: '2026-12-24'
name: complydoc
nav: Providers
network: true
overview: 'complydoc is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Document Processing, PII Masking, Prompt Injection, and RAG.


  complydoc''s developer surface includes CLI, changelog, sandbox, documentation, getting-started guide, API reference, support, and 17 more developer resources.'
plans:
- name: complydoc Plans Pricing
  plan_count: 0
  slug: complydoc-io-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: complydoc Rate Limits
  slug: complydoc-io-rate-limits
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 22.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.44
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 56.7
    operational_transparency: 35.7
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: complydoc Domain Security
  slug: complydoc-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: complydoc Vulnerability Disclosure
  slug: complydoc-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 1
skills:
- name: complydoc
  slug: complydoc-io-complydoc
  url: https://artifacts.apis.io/complydoc-io/skills/complydoc-io-complydoc.md
slug: complydoc-io
tags:
- Company
- Document Processing
- PII Masking
- Prompt Injection
- RAG
- MCP
- Open Source
- Python
- Privacy
- AI Security
website: https://complydoc.io/
---
