---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: RESTful API for the Ocular Foundry multimodal data platform. The current documented capability is programmatic download of files and dataset version exports from an Ocular workspace, authenticated wit
  name: Ocular API
  slug: ocular-api
- description: Remote Model Context Protocol server, hosted with the Ocular AI documentation, that lets agents search and read the public docs without crawling pages. It does not operate the Foundry platform.
  name: Ocular AI Documentation MCP
  slug: ocular-docs-mcp
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/ocular-ai/conventions/ocular-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ocular-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ocular-ai/authentication/ocular-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ocular-ai-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.useocular.com/
- group: design
  href: https://artifacts.apis.io/ocular-ai/lifecycle/ocular-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ocular-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ocular-ai/errors/ocular-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/ocular-ai-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/ocular-ai/llms/ocular-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ocular-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/ocular-ai/a2a/ocular-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ocular-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/ocular-ai/mcp/ocular-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ocular-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ocular-ai/well-known/ocular-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ocular-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/ocular-ai/hosts/ocular-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ocular-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/ocular-ai/integrations/ocular-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ocular-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ocular-ai/vendors/ocular-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ocular-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/ocular-ai/packages/ocular-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/ocular-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/ocular-ai/packages/ocular-ai-packages.yml
  title: ''
  type: Packages
  url: packages/ocular-ai-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.useocular.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.useocular.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.useocular.com/getting-started/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.useocular.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OcularEngineering
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.useocular.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.useocular.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://foundry.useocular.com/
- group: operate
  title: ''
  type: Support
  url: https://www.useocular.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/use-ocular
- group: other
  title: ''
  type: X
  url: https://x.com/OcularHQ
- group: auth
  href: https://artifacts.apis.io/ocular-ai/security/ocular-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ocular-ai-domain-security.yml
created: '2026-12-23'
description: Ocular AI (Ocular AI, Inc., San Francisco) is a Y Combinator-backed post-training data research lab that encodes human voice, vision, reasoning and expertise into training data through its Expert Network and Data Foundry, and publishes speech and agent benchmarks such as Converse-STT, Converse-Diarization and Horizon-SRE. Its Ocular Foundry platform covers multimodal data curation, annotation and model training, with a REST API and a Python SDK (ocular-ai) for downloading dataset version exports.
image: https://www.useocular.com/icon.png
layout: provider
mcp_servers:
- description: Remote MCP server for the Ocular AI documentation site (hosted by Mintlify). It searches and reads the public docs; it does not operate the Ocular Foundry platform or its API. initialize returned serv
  name: Ocular AI Documentation MCP
  slug: ocular-ai-documentation-mcp
modified: '2026-12-23'
name: Ocular AI
nav: Providers
network: true
overview: 'Ocular AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Training Data, Data Annotation, Computer Vision, AI Benchmarks, and Datasets.


  Ocular AI''s developer surface includes authentication, documentation, getting-started guide, engineering blog, signup flow, support, and 20 more developer resources.'
plans:
- name: Ocular AI Plans Pricing
  plan_count: 0
  slug: ocular-ai-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Ocular AI Rate Limits
  slug: ocular-ai-rate-limits
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 15.1
      score: 16.2
      weight: 0.15
    base: 24.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.98
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Ocular AI Authentication
  slug: ocular-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Ocular AI Domain Security
  slug: ocular-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ocular-ai
tags:
- Training Data
- Data Annotation
- Computer Vision
- AI Benchmarks
- Datasets
- Machine Learning
website: https://www.useocular.com
---
