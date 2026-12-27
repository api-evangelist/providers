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
api_count: 0
artifact_total: 4
common:
- group: build
  href: https://artifacts.apis.io/ingero-io/cli/ingero-io-cli.yml
  title: ''
  type: CLI
  url: cli/ingero-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/ingero-io/changelog/ingero-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ingero-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/ingero-io/lifecycle/ingero-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ingero-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ingero-io/conformance/ingero-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ingero-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ingero-io/llms/ingero-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ingero-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/ingero-io/mcp/ingero-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ingero-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/ingero-io/hosts/ingero-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ingero-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/ingero-io/integrations/ingero-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ingero-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ingero-io/vendors/ingero-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ingero-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/ingero-io/packages/ingero-io-packages.yml
  title: ''
  type: SDKs
  url: packages/ingero-io-packages.yml
- group: build
  href: https://artifacts.apis.io/ingero-io/packages/ingero-io-packages.yml
  title: ''
  type: Packages
  url: packages/ingero-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/ingero-io/security/ingero-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ingero-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ingero.io/
- group: company
  title: ''
  type: Blog
  url: https://ingero.io/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ingero.io/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ingero-io
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://ingero.io/
  reason: no-developer-program
  state: none
created: '2026-12-25'
description: Ingero builds GPU efficiency tooling for AI inference at scale. Its open-source ingero agent is an eBPF-based GPU causal observability tool for Linux that traces CUDA runtime, driver, NCCL and host events with low overhead, assembles causal chains explaining GPU stalls, and exposes them through a CLI, an HTTPS dashboard, OTLP/Prometheus export and a self-hosted Model Context Protocol server listed in the official MCP Registry. Ingero Scan measures the Model FLOPs Utilization gap behind reported GPU utilization for vLLM and SGLang. The ingero.io site currently reads 'Coming soon'.
image: https://ingero.io/wp-content/uploads/2026/06/contact-email.png
layout: provider
mcp_servers:
- description: MCP server; 10 tools listed.
  name: Ingero MCP Server
  slug: io-github-ingero-io-ingero
modified: '2026-12-25'
name: Ingero
nav: Providers
network: true
overview: 'Ingero is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, GPU, Observability, eBPF, and MCP.


  Ingero''s developer surface includes CLI, changelog, engineering blog, and 13 more developer resources.'
plans:
- name: Ingero Plans Pricing
  plan_count: 0
  slug: ingero-io-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Ingero Rate Limits
  slug: ingero-io-rate-limits
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 15.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.63
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.0
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ingero Domain Security
  slug: ingero-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ingero-io
tags:
- Company
- GPU
- Observability
- eBPF
- MCP
- Inference
- CUDA
- Open Source
website: https://ingero.io/
---
