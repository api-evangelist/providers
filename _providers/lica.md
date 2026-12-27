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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/lica-world/DesignMCP/issues
- group: company
  title: ''
  type: Website
  url: https://www.lica.world/
- group: company
  title: ''
  type: Blog
  url: https://www.lica.world/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lica-world
- group: start
  title: ''
  type: SignUp
  url: https://www.lica.world/early-access
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lica.world/tc-agency
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lica.world/privacy-policy
- group: agent
  href: https://artifacts.apis.io/lica/mcp/lica-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lica-mcp.yml
- group: build
  title: DesignMCP
  type: SourceCode
  url: https://github.com/lica-world/DesignMCP
- group: build
  title: GDB — Graphic Design Benchmark
  type: SourceCode
  url: https://github.com/lica-world/GDB
- group: build
  title: lica-dataset
  type: SourceCode
  url: https://github.com/lica-world/lica-dataset
- group: other
  title: ''
  type: Research
  url: https://www.lica.world/research
- group: agent
  href: https://artifacts.apis.io/lica/llms/lica-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lica-llms.txt
- group: auth
  href: https://artifacts.apis.io/lica/security/lica-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lica-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/lica/terms/lica-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lica-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lica/privacy/lica-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lica-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/lica/data-license/lica-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lica-data-license.yml
created: '2026-07-17'
description: Lica is an AI research company building a substrate to train and evaluate AI models to be capable design partners across expressions of taste and consumption. Its research spans spatial reasoning and composition, layout generation and editing, vector-graphics (SVG) understanding, personalization and brand identity, and animation generation. Lica publishes the LICA dataset of layered graphic-design compositions and GDB (Graphic Design Benchmark), a real-world benchmark that scores frontier models on designer workflows across layout, typography, infographics, template semantics and animation. The company is backed by Accel, South Park Commons and Village Global. As of July 2026 Lica ships no public API, developer portal or API reference; product access is an email waitlist and its public developer surface is the lica-world GitHub organization, including the first-party DesignMCP MCP server.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lica.png
layout: provider
mcp_servers:
- description: Remote MCP server over HTTP; 10 tools listed.
  name: Lica MCP Server
  slug: designmcp
modified: '2026-07-19'
name: Lica
nav: Providers
network: true
overview: 'Lica is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, B2B, Artificial Intelligence, Machine Learning, and Graphic Design.


  Lica''s developer surface includes engineering blog, signup flow, and 15 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 17.9
      score: 9.0
      weight: 0.15
    base: 14.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.91
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.0
    operational_transparency: 4.8
  previous_composite: 12.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lica/lica-2026-10-11T191115.png
security:
- kind: domain-security
  name: Lica Domain Security
  slug: lica-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: lica
tags:
- Company
- B2B
- Artificial Intelligence
- Machine Learning
- Graphic Design
- Generative AI
- Benchmarks
- Datasets
- MCP
- Research
website: https://www.lica.world/
---
