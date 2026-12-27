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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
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
  score: 37.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Opute Host Agent Agentic Access
  operation_count: 2
  slug: opute-io-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: http://127.0.0.1:3014
  baseurl_source: declared
  description: The Health API from Opute Host Agent, for health.
  name: Opute Host Agent Health API
  slug: opute-io-health-api
- baseURL: http://127.0.0.1:3014
  baseurl_source: declared
  description: The Mcp API from Opute Host Agent, for mcp.
  name: Opute Host Agent MCP API
  slug: opute-io-mcp-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/opute-io/mcp/opute-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/opute-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/opute-io/agentic-access/opute-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opute-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/opute-io/rules/opute-io-rules.yml
  title: ''
  type: Spectral
  url: rules/opute-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/opute-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/opute-io/cli/opute-io-cli.yml
  title: ''
  type: CLI
  url: cli/opute-io-cli.yml
- group: design
  href: https://artifacts.apis.io/opute-io/conventions/opute-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/opute-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/opute-io/conventions/opute-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/opute-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/wunderous/opute-host-agent/blob/main/SECURITY.md
- group: operate
  href: https://artifacts.apis.io/opute-io/lifecycle/opute-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/opute-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/opute-io/lifecycle/opute-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/opute-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/opute-io/errors/opute-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/opute-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/opute-io/errors/opute-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opute-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opute-io/conformance/opute-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opute-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/opute-io/llms/opute-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opute-io-llms.txt
- group: build
  href: https://artifacts.apis.io/opute-io/mcp/opute-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/opute-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/opute-io/well-known/opute-io-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/opute-io-www-security.txt
- group: auth
  href: https://artifacts.apis.io/opute-io/well-known/opute-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/opute-io-security.txt
- group: agent
  href: https://artifacts.apis.io/opute-io/well-known/opute-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opute-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/opute-io/hosts/opute-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/opute-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/opute-io/integrations/opute-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/opute-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/opute-io/vendors/opute-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/opute-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/opute-io/packages/opute-io-packages.yml
  title: ''
  type: SDKs
  url: packages/opute-io-packages.yml
- group: build
  href: https://artifacts.apis.io/opute-io/packages/opute-io-packages.yml
  title: ''
  type: Packages
  url: packages/opute-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/opute-io/authentication/opute-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opute-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://opute.io/
- group: auth
  href: https://artifacts.apis.io/opute-io/security/opute-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/opute-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/opute-io/security/opute-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opute-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://opute.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://opute.io/docs/get-started/
- group: docs
  title: ''
  type: APIReference
  url: https://opute.io/docs/openapi/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wunderous
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/wunderous/opute-host-agent
- group: operate
  title: ''
  type: Support
  url: https://opute.io/docs/troubleshooting/
created: '2026-12-25'
description: 'Opute Host Agent is open-source (MIT) software from Opute that lets AI assistants such as Claude, Cursor or VS Code operate Linux machines you own through typed MCP tools instead of a shell: host inspection, Incus VMs and containers, K3s clusters, databases, OCI image registries and Cloudflare tunnels. It runs on the host as a Streamable HTTP MCP server on loopback, is read-only until the operator grants mutations, declares the effect of every tool and redacts secrets from results. Opute Platform coordinates authorized work across hosts while Host Agent executes each host-scoped operation.'
image: https://www.opute.io/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server over streamable HTTP requiring an API key; 139 tools listed.
  name: Opute Host Agent
  slug: opute-host-agent
modified: '2026-12-25'
name: Opute Host Agent
nav: Providers
network: true
overview: 'Opute Host Agent publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Health API and MCP API. Tagged areas include Company, MCP, Infrastructure, Kubernetes, and Virtual Machines.


  The Opute Host Agent catalog on APIs.io includes 1 Spectral governance ruleset.


  Opute Host Agent''s developer surface includes CLI, authentication, documentation, getting-started guide, API reference, support, and 27 more developer resources.'
plans:
- name: Opute Host Agent Plans Pricing
  plan_count: 0
  slug: opute-io-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Opute Host Agent Rate Limits
  slug: opute-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Opute Host Agent API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: opute-io-rules
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.99
  coverage:
    artifact_dirs: 22
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 57.4
    developer_ergonomics: 62.2
    discoverability: 81.7
    operational_transparency: 21.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Opute Host Agent Authentication
  slug: opute-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Opute Host Agent Domain Security
  slug: opute-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Opute Host Agent Vulnerability Disclosure
  slug: opute-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: read-only-host-check
  slug: opute-io-read-only-host-check
  url: https://artifacts.apis.io/opute-io/skills/opute-io-read-only-host-check.md
slug: opute-io
tags:
- Company
- MCP
- Infrastructure
- Kubernetes
- Virtual Machines
- DevOps
- Open Source
- AI Agents
website: https://opute.io/
---
