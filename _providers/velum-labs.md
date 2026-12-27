---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: build
  href: https://artifacts.apis.io/velum-labs/cli/velum-labs-cli.yml
  title: ''
  type: CLI
  url: cli/velum-labs-cli.yml
- group: agent
  href: https://artifacts.apis.io/velum-labs/mcp/velum-labs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/velum-labs-mcp.yml
- group: other
  href: https://artifacts.apis.io/velum-labs/hosts/velum-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/velum-labs-hosts.yml
- group: build
  href: https://artifacts.apis.io/velum-labs/integrations/velum-labs-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/velum-labs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/velum-labs/vendors/velum-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/velum-labs-vendors.yml
- group: build
  href: https://artifacts.apis.io/velum-labs/packages/velum-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/velum-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/velum-labs/packages/velum-labs-packages.yml
  title: ''
  type: Packages
  url: packages/velum-labs-packages.yml
- group: auth
  href: https://artifacts.apis.io/velum-labs/security/velum-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/velum-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://velum-labs.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/velum-labs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://velum-labs.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://velum-labs.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://velum-labs.com/contact?type=waitlist
- group: operate
  title: ''
  type: Support
  url: https://velum-labs.com/contact
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://velum-labs.com/privacy
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.velum-labs.com/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Velum Labs is a Y Combinator-backed San Francisco startup, founded in 2025, building self-serve, ultra fast inference for open-source models that runs on GPUs inside the customer's own AWS, Google Cloud or Azure account, with Velum's control plane outside the boundary. Its products are Dedicated Inference, Portable KV Cache (reusing a computed KV cache on a different model) and Composable KV Cache (assembling prompts from cached blocks in any order); access is currently by waitlist and no public API reference is published. The company also publishes open-source developer tools on GitHub, including the FusionKit and RouteKit CLIs for model fusion and gateway routing behind coding agents, and Atlas, a data stack discovery CLI and local MCP server.
image: https://velum-labs.com/opengraph-image?365915af0088a45b
layout: provider
mcp_servers:
- description: Atlas is Velum Labs' open-source data stack discovery CLI + MCP server; it maps BigQuery, Postgres, Snowflake, dbt, Airflow, Looker, Fivetran and Metabase into a local graph and exposes it to AI clien
  name: Velum Labs Atlas MCP server
  slug: atlas
modified: '2026-12-24'
name: Velum Labs
nav: Providers
network: true
overview: 'Velum Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Inference, GPU, and LLM.


  Velum Labs'' developer surface includes CLI, signup flow, support, and 12 more developer resources.'
plans:
- name: Velum Labs Plans Pricing
  plan_count: 0
  slug: velum-labs-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Velum Labs Rate Limits
  slug: velum-labs-rate-limits
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.55
      facet: regulatory
      mean: 15.1
      score: 11.4
      weight: 0.15
    base: 15.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.62
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 48.3
    operational_transparency: 4.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Velum Labs Domain Security
  slug: velum-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: velum-labs
tags:
- Company
- Artificial Intelligence
- Inference
- GPU
- LLM
- Open Source
- MCP
- CLI
- Y Combinator
website: https://velum-labs.com/
---
