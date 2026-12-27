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
- group: company
  title: ''
  type: Website
  url: https://codekarma.ai
- group: company
  title: ''
  type: Blog
  url: https://codekarma.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://codekarma.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://codekarma.ai/terms
- group: auth
  title: ''
  type: Compliance
  url: https://codekarma.ai/security
- group: agent
  href: https://artifacts.apis.io/codekarma/llms/codekarma-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codekarma-llms.txt
- group: agent
  href: https://artifacts.apis.io/codekarma/mcp/codekarma-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/codekarma-mcp.yml
- group: design
  href: https://artifacts.apis.io/codekarma/conformance/codekarma-conformance.yml
  title: ''
  type: Conformance
  url: conformance/codekarma-conformance.yml
- group: auth
  href: https://artifacts.apis.io/codekarma/security/codekarma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codekarma-domain-security.yml
- group: other
  href: https://artifacts.apis.io/codekarma/privacy/codekarma-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/codekarma-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/codekarma/compliance/codekarma-compliance.yml
  title: ''
  type: Attestations
  url: compliance/codekarma-compliance.yml
created: '2026-07-17'
description: CodeKarma is a production intelligence platform that maps 100% of production traffic directly to source code, giving engineering teams and AI agents code-level visibility into how software actually behaves in production. Its products include KarmaLens (an IDE plugin for JetBrains and VS Code surfacing dead code, method frequency, and performance hotspots), KarmaDomain (live API-level dependency graphs across microservices, databases, and async systems), KarmaPulse (an operations command center with API health, error drift, and AI root cause analysis), and KarmaIQ (an MCP server that feeds production context to AI coding agents such as Cursor, Windsurf, GitHub Copilot, and Claude). Deployed as managed SaaS or bring-your-own-cloud (AWS, Azure, GCP), CodeKarma is SOC 2 Type 2 certified and collects only behavioral telemetry — no PII, payloads, or request bodies. Founded by Anantharam Vanchi Prakash and Priyanka Nahata, based in Bengaluru, India, and backed by Prosus, Accel, Xeed
  Ventures, SenseAI Ventures, and Stargazer Ventures.
image: https://codekarma.ai/og-default.png
layout: provider
mcp_servers:
- description: KarmaIQ is CodeKarma's MCP (Model Context Protocol) server that provides production context to AI coding agents for deterministic debugging and root cause analysis. It exposes a blended, production-gr
  name: KarmaIQ
  slug: karmaiq
modified: '2026-07-18'
name: CodeKarma
nav: Providers
network: true
overview: 'CodeKarma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Production Intelligence, Observability, and AI Agents.


  CodeKarma''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 15.1
      score: 15.5
      weight: 0.15
    base: 14.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.58
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 14.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/codekarma/codekarma-2026-07-25T205918.png
security:
- kind: domain-security
  name: CodeKarma Domain Security
  slug: codekarma-domain-security
  summary_line: TLSv1.3
slug: codekarma
tags:
- Company
- Artificial Intelligence
- Production Intelligence
- Observability
- AI Agents
- MCP
- Developer Tools
- Code Analysis
website: https://codekarma.ai
---
