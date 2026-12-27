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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  title: ''
  type: Security
  url: https://www.vals.ai/vulnerability-disclosure-program
- group: other
  href: https://artifacts.apis.io/vals-ai/a2a/vals-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/vals-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/vals-ai/mcp/vals-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vals-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/vals-ai/hosts/vals-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vals-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/vals-ai/integrations/vals-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/vals-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vals-ai/vendors/vals-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vals-ai-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.vals.ai/news
- group: auth
  href: https://artifacts.apis.io/vals-ai/security/vals-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vals-ai-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Blog
  url: https://www.vals.ai/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.vals.ai/blogs/rss.xml
- group: auth
  href: https://artifacts.apis.io/vals-ai/security/vals-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vals-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vals.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vals.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.vals.ai/get_started/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.vals.ai
- group: start
  title: ''
  type: SignUp
  url: https://platform.vals.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.platform.vals.ai/privacy/Product_Privacy_Statement.pdf
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vals-ai
- group: company
  title: ''
  type: Twitter
  url: https://x.com/ValsAI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vals-ai/
- group: agent
  href: https://artifacts.apis.io/vals-ai/llms/vals-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vals-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/vals-ai/packages/vals-ai-packages.yml
  title: ''
  type: Packages
  url: packages/vals-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/vals-ai/packages/vals-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/vals-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/vals-ai/cli/vals-ai-cli.yml
  title: ''
  type: CLI
  url: cli/vals-ai-cli.yml
- group: auth
  href: https://artifacts.apis.io/vals-ai/authentication/vals-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vals-ai-authentication.yml
- group: other
  href: https://artifacts.apis.io/vals-ai/privacy/vals-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vals-ai-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vals-ai/valkyrie
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.vals.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.vals.ai/.well-known/skills/index.json
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://docs.vals.ai/mcp
  - status: 200
    url: https://vals.ai
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Vals AI is an independent AI model evaluation company that publishes private, domain-specific benchmarks in legal, tax, finance, medical, and coding domains, and operates the Vals Platform - scalable evaluation infrastructure that lets labs and engineering teams build test suites, run LLM evaluations with LLM-as-judge and expert review, and wire evals into CI/CD. Developers work with the platform through the valsai Python SDK, the vals CLI, and a GitHub Action; the company is backed by 8VC, a16z, and Bloomberg Beta.
image: https://www.vals.ai/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at docs.vals.ai; 3 tools listed.
  name: Vals AI documentation MCP server
  slug: vals-ai-documentation-mcp-server
modified: '2026-10-06'
name: Vals Ai
nav: Providers
network: true
overview: 'Vals Ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, LLM, Evaluation, and Benchmarks.


  Vals Ai''s developer surface includes engineering blog, documentation, getting-started guide, signup flow, CLI, authentication, and 23 more developer resources.'
random_paper: 5
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.05
      facet: regulatory
      mean: 15.1
      score: 22.1
      weight: 0.15
    base: 25.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.93
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 66.7
    discoverability: 60.0
    operational_transparency: 14.3
  previous_composite: 26.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vals-ai/vals-ai-2026-09-02T165343.png
security:
- kind: authentication
  name: Vals Ai Authentication
  slug: vals-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Vals Ai Domain Security
  slug: vals-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Vals Ai Vulnerability Disclosure
  slug: vals-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vals-ai
tags:
- Company
- Artificial Intelligence
- LLM
- Evaluation
- Benchmarks
- Model Testing
- Legal
- Finance
website: https://vals.ai
---
