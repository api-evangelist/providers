---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: ComputeGpu Agentic Access
  operation_count: 10
  slug: computegpu-com-agentic-access
  summary_line: 10 operations · 6 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://computegpu.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Gpu API from ComputeGpu — 9 operation(s) for gpu.
  name: ComputeGpu Gpu API
  slug: computegpu-com-gpu-api
- baseURL: https://computegpu.com
  baseurl_source: declared
  description: The Signup API from ComputeGpu — 1 operation(s) for signup.
  name: ComputeGpu Signup API
  slug: computegpu-com-signup-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/computegpu-com/capabilities/computegpu-com-capability-edges.yml
  title: ComputeGpu Business Capability Map
  type: CapabilityMap
  url: capabilities/computegpu-com-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/computegpu-com/integrations/computegpu-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/computegpu-com-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/computegpu-com/agentic-access/computegpu-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/computegpu-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/computegpu-com/plans/computegpu-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/computegpu-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/computegpu-com/rules/computegpu-com-rules.yml
  title: ''
  type: Spectral
  url: rules/computegpu-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/computegpu-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/computegpu-com/cli/computegpu-com-cli.yml
  title: ''
  type: CLI
  url: cli/computegpu-com-cli.yml
- group: design
  href: https://artifacts.apis.io/computegpu-com/conventions/computegpu-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/computegpu-com-conventions.yml
- group: operate
  href: https://artifacts.apis.io/computegpu-com/lifecycle/computegpu-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/computegpu-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/computegpu-com/lifecycle/computegpu-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/computegpu-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/computegpu-com/errors/computegpu-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/computegpu-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/computegpu-com/conformance/computegpu-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/computegpu-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/computegpu-com/overlays/computegpu-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/computegpu-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/computegpu-com/llms/computegpu-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/computegpu-com-llms.txt
- group: build
  href: https://artifacts.apis.io/computegpu-com/mcp/computegpu-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/computegpu-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/computegpu-com/mcp/computegpu-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/computegpu-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/computegpu-com/well-known/computegpu-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/computegpu-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/computegpu-com/hosts/computegpu-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/computegpu-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/computegpu-com/packages/computegpu-com-packages.yml
  title: ''
  type: SDKs
  url: packages/computegpu-com-packages.yml
- group: build
  href: https://artifacts.apis.io/computegpu-com/packages/computegpu-com-packages.yml
  title: ''
  type: Packages
  url: packages/computegpu-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/computegpu-com/authentication/computegpu-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/computegpu-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/computegpu-com/security/computegpu-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/computegpu-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://computegpu.com/
- group: docs
  title: ''
  type: Documentation
  url: https://computegpu.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://computegpu.com/docs#gpu-api
- group: start
  title: ''
  type: GettingStarted
  url: https://computegpu.com/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://computegpu.com/marketplace
- group: start
  title: ''
  type: SignUp
  url: https://computegpu.com/auth/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://computegpu.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://computegpu.com/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://computegpu.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/computegpu-com/terms/computegpu-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/computegpu-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/computegpu-com/privacy/computegpu-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/computegpu-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/computegpu-com/eligibility/computegpu-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/computegpu-com-eligibility.yml
created: '2026-11-04'
description: ComputeGpu (computegpu.com) is a cloud GPU rental platform operated as a division of Tyga.Cloud Ltd (company number 14643275, registered in England and Wales). It rents single GPU instances and multi-node InfiniBand clusters across 21 GPU models (RTX 3060 to B200/GB200) with per-second billing from $0.12/hr, spot pricing, and an Ollama-compatible inference endpoint per instance. Developers and AI agents provision GPUs through a REST API (https://computegpu.com/api/v1), the `computegpu` npm CLI, and a local stdio MCP server (`computegpu mcp-serve`) for Claude Code, Cursor and Cline.
image: https://prodmedia.tyga.host/public/tyga.cloud/landing/computegpu.com/computegpu-black-words.svg
layout: provider
mcp_servers:
- description: Official ComputeGpu MCP server, published to the official MCP Registry as io.github.jyswee/computegpu (repository github.com/jyswee/computegpu-cli, author Joe Wee <joe@tyga.cloud>, websiteUrl https://
  name: ComputeGpu MCP Server
  slug: computegpu-mcp-server
modified: '2026-11-04'
name: ComputeGpu
nav: Providers
network: true
overview: 'ComputeGpu publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Gpu API and Signup API. Tagged areas include Company, GPU Cloud, AI Infrastructure, Compute, and Machine Learning.


  The ComputeGpu catalog on APIs.io includes 1 Spectral governance ruleset.


  ComputeGpu''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 27 more developer resources.'
plans:
- name: ComputeGpu Plans Pricing
  plan_count: 3
  slug: computegpu-com-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: ComputeGpu Rate Limits
  slug: computegpu-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: ComputeGpu API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: computegpu-com-rules
score:
  band: developing
  composite: 48.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.88
  coverage:
    artifact_dirs: 28
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 50.0
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ComputeGpu Authentication
  slug: computegpu-com-authentication
  summary_line: http · 3 schemes
- kind: domain-security
  name: ComputeGpu Domain Security
  slug: computegpu-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: computegpu-com-onboard-and-activate
  slug: computegpu-com-onboard-and-activate
  url: https://artifacts.apis.io/computegpu-com/skills/computegpu-com-onboard-and-activate.md
- name: computegpu-com-rent-a-gpu
  slug: computegpu-com-rent-a-gpu
  url: https://artifacts.apis.io/computegpu-com/skills/computegpu-com-rent-a-gpu.md
slug: computegpu-com
tags:
- Company
- GPU Cloud
- AI Infrastructure
- Compute
- Machine Learning
- Inference
- LLM
- MCP
- CLI
website: https://computegpu.com/
---
