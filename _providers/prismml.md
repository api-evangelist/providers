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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
    cli: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Self-hosted OpenAI-compatible inference server shipped in PrismML's Bonsai-demo repository (a configured llama-server, or an mlx-vlm server on Apple Silicon). It serves chat completions with image inp
  name: Bonsai OpenAI-Compatible Local Server
  slug: bonsai-local-server
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/prismml/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/prismml/conventions/prismml-conventions.yml
  title: ''
  type: Conventions
  url: conventions/prismml-conventions.yml
- group: auth
  href: https://artifacts.apis.io/prismml/authentication/prismml-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prismml-authentication.yml
- group: agent
  href: https://artifacts.apis.io/prismml/llms/prismml-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prismml-llms.txt
- group: other
  href: https://artifacts.apis.io/prismml/a2a/prismml-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/prismml-a2a.yml
- group: agent
  href: https://artifacts.apis.io/prismml/mcp/prismml-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/prismml-mcp.yml
- group: agent
  href: https://artifacts.apis.io/prismml/well-known/prismml-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prismml-well-known.yml
- group: other
  href: https://artifacts.apis.io/prismml/hosts/prismml-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/prismml-hosts.yml
- group: build
  href: https://artifacts.apis.io/prismml/integrations/prismml-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/prismml-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/prismml/vendors/prismml-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/prismml-vendors.yml
- group: build
  href: https://artifacts.apis.io/prismml/packages/prismml-packages.yml
  title: ''
  type: SDKs
  url: packages/prismml-packages.yml
- group: build
  href: https://artifacts.apis.io/prismml/packages/prismml-packages.yml
  title: ''
  type: Packages
  url: packages/prismml-packages.yml
- group: auth
  href: https://artifacts.apis.io/prismml/security/prismml-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prismml-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prismml.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.prismml.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.prismml.com/get-started/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PrismML-Eng
- group: company
  title: ''
  type: Blog
  url: https://prismml.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://prismml.com/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prismml.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prismml.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://docs.prismml.com/resources/community
- group: operate
  title: ''
  type: Community
  url: https://huggingface.co/prism-ml
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/prismml
- group: company
  title: ''
  type: Twitter
  url: https://x.com/PrismML
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/prismml
- group: company
  title: ''
  type: Partners
  url: https://prismml.com/partnerships
- group: company
  title: ''
  type: About
  url: https://prismml.com/about
- group: company
  title: ''
  type: Careers
  url: https://prismml.com/careers
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://prismml.com/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://prismml.com/privacy
created: '2026-12-23'
description: PrismML (Prism ML, Inc.) is a Caltech-originated AI research company building ultra-dense, low-bit models. Its Bonsai family (Ternary Bonsai 2.5 27B and Bonsai 2 9B, 4B and 2B vision-language models, plus Bonsai Image) packs weights to one or two bits so capable reasoning, vision and tool-calling models run on laptops, phones and edge devices. The models are open weights under Apache 2.0 on Hugging Face; developers run them locally through llama.cpp or MLX and call them via a self-hosted OpenAI-compatible server.
image: https://cdn.prod.website-files.com/697a3312d33c2cc715ec3899/69cae04a19115963ea13d12d_prism-og-img%20(2).png
layout: provider
mcp_servers:
- description: Documentation MCP server served from the PrismML Bonsai docs host (Mintlify). It searches and reads the Bonsai documentation; it is a docs-retrieval surface, not an MCP interface to the Bonsai models.
  name: Bonsai documentation MCP server
  slug: bonsai
modified: '2026-12-23'
name: PrismML
nav: Providers
network: true
overview: 'PrismML is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Models, Edge AI, Model efficiency, Intelligence density, and Open Weights.


  PrismML''s developer surface includes authentication, documentation, getting-started guide, engineering blog, support, and 26 more developer resources.'
plans:
- name: PrismML Plans Pricing
  plan_count: 0
  slug: prismml-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: PrismML Rate Limits
  slug: prismml-rate-limits
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.47
      facet: regulatory
      mean: 17.9
      score: 21.0
      weight: 0.15
    base: 21.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.02
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 68.3
    operational_transparency: 4.8
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 21.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PrismML Authentication
  slug: prismml-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PrismML Domain Security
  slug: prismml-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: prismml
tags:
- AI Models
- Edge AI
- Model efficiency
- Intelligence density
- Open Weights
- LLM
- Local Inference
- OpenAI-Compatible
website: https://prismml.com/
---
