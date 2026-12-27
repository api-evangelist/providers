---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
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
    auth_clarity: served
    cli: quarter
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
    mcp_server: platform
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
  score: 23.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/gigaio/security/gigaio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gigaio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gigaio.com/
- group: operate
  title: ''
  type: Support
  url: https://gigaio.com/support/
- group: start
  title: ''
  type: Login
  url: https://gigaio.com/sign-in-to-gigaio-support/
- group: company
  title: ''
  type: Blog
  url: https://gigaio.com/news/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gigaio.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gigaio.com/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/gigaio/well-known/gigaio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gigaio-well-known.yml
- group: agent
  href: https://artifacts.apis.io/gigaio/mcp/gigaio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gigaio-mcp.yml
- group: auth
  href: https://artifacts.apis.io/gigaio/authentication/gigaio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gigaio-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gigaio/scopes/gigaio-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gigaio-scopes.yml
- group: design
  href: https://artifacts.apis.io/gigaio/conformance/gigaio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gigaio-conformance.yml
- group: design
  href: https://artifacts.apis.io/gigaio/conventions/gigaio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gigaio-conventions.yml
- group: design
  href: https://artifacts.apis.io/gigaio/lifecycle/gigaio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gigaio-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/gigaio/plans/gigaio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gigaio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gigaio/rate-limits/gigaio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gigaio-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/gigaio/cli/gigaio-cli.yml
  title: ''
  type: CLI
  url: cli/gigaio-cli.yml
- group: agent
  href: https://artifacts.apis.io/gigaio/llms/gigaio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gigaio-llms.txt
- group: commercial
  href: https://artifacts.apis.io/gigaio/terms/gigaio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gigaio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gigaio/privacy/gigaio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gigaio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gigaio/eligibility/gigaio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gigaio-eligibility.yml
created: '2026-08-21'
description: GigaIO is a Carlsbad, California hardware and software company building datacenter-class computing for the edge. Its current product line is Gryf, a carry-on suitcase-sized, ruggedized, field-serviceable AI supercomputer built from hot-swappable Accelerator, Compute, Network and Storage sleds, plus Manticore for larger deployments. The company was founded around FabreX, a PCIe/CXL-based composable memory fabric that disaggregates GPUs, FPGAs, NVMe and DRAM into dynamically composed clusters and is managed with DMTF Redfish RESTful APIs and a FabreX CLI that integrates with Ansible, Chef, Puppet, Slurm, OpenPBS, LSF and Kubernetes. In April 2026 GigaIO sold its datacenter technology and assets — including SuperNODE and FabreX — to d-Matrix, and refocused the company on edge AI inferencing. GigaIO publishes no public developer portal, API reference or machine-readable specification; the API documentation and knowledge base sit behind its Atlassian-hosted customer support portal.
  It does run a remote Model Context Protocol server on gigaio.com, protected by OAuth 2.0 with PKCE.
image: https://gigaio.com/wp-content/uploads/2020/09/logo.svg
layout: provider
mcp_servers:
- description: GigaIO runs a remote Model Context Protocol server on its own domain at https://gigaio.com/wp-json/mcp/mcp-oauth-server, advertised through an RFC 9728 protected-resource document and backed by an RFC
  name: GigaIO MCP Server
  slug: gigaio-mcp-oauth-server
modified: '2026-08-21'
name: GigaIO
nav: Providers
network: true
overview: 'GigaIO is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Composable Infrastructure, Edge Computing, Artificial Intelligence, and High Performance Computing.


  GigaIO''s developer surface includes support, engineering blog, authentication, CLI, and 17 more developer resources.'
plans:
- name: GigaIO Plans Pricing
  plan_count: 0
  slug: gigaio-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: GigaIO Rate Limits
  slug: gigaio-rate-limits
scopes:
- name: GigaIO Scopes
  scope_count: 1
  slug: gigaio-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 15.1
      score: 26.0
      weight: 0.15
    base: 20.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.23
  coverage:
    artifact_dirs: 20
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 51.7
    operational_transparency: 0.0
  previous_composite: 22.2
  provenance:
    conformance: first-party
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gigaio/gigaio-2026-09-02T145606.png
security:
- kind: authentication
  name: GigaIO Authentication
  slug: gigaio-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: GigaIO Domain Security
  slug: gigaio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gigaio
tags:
- Company
- Composable Infrastructure
- Edge Computing
- Artificial Intelligence
- High Performance Computing
- Data Center
- Hardware
- GPU
- PCIe
- Infrastructure as Code
website: https://gigaio.com/
---
