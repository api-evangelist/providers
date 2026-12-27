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
    agent_skills: partial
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
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 10.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/fmind-dev/security/fmind-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/fmind-dev-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/fmind-dev/llms/fmind-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fmind-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/fmind-dev/mcp/fmind-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fmind-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/fmind-dev/well-known/fmind-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fmind-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/fmind-dev/well-known/fmind-dev-fmind-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fmind-dev-fmind-security.txt
- group: agent
  href: https://artifacts.apis.io/fmind-dev/well-known/fmind-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fmind-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/fmind-dev/hosts/fmind-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fmind-dev-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fmind.dev/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.fmind.dev/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fmind
- group: auth
  href: https://artifacts.apis.io/fmind-dev/security/fmind-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fmind-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fmind-dev/security/fmind-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fmind-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fmind.dev/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fmind/mlops-coding-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fmind/dot
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fmind/agent-supagents
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fmind/brain-framework
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fmind/mcp-context-benchmark
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fmind/www
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fmind/cli
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://fmind.dev/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-08'
  detail: No public API documentation or machine‑readable contract was found; the site only describes consulting services.
  evidence:
  - status: 404
    url: https://www.fmind.dev/api
  reason: not-a-software-company
  state: none
created: '2026-11-08'
description: Fmind is a freelance AI architect consultancy based in Luxembourg, offering AI agent orchestration, MLOps platform deployment, and security-first AI solutions. Founder Médéric Hurier brings a PhD in AI and Computer Security, extensive experience with enterprise AI platforms, and advisory roles in venture capital. The service portfolio includes AI architecture consulting, paid mentoring, and knowledge sharing through articles and courses.
image: https://www.fmind.dev/static/img/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.fmind.dev.
  name: Fmind MCP Server
  slug: fmind-dev-mcp-yml
modified: '2026-11-08'
name: Fmind
nav: Providers
network: true
overview: Fmind is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Consulting, Freelance, Luxembourg, and MLOps.
random_paper: 10
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    base: 11.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.4
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 70.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - luxembourg
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 12.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fmind-dev/fmind-dev-2026-12-08T210258.png
security:
- kind: domain-security
  name: Fmind Domain Security
  slug: fmind-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Fmind Vulnerability Disclosure
  slug: fmind-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: fmind-dev
tags:
- Artificial Intelligence
- Consulting
- Freelance
- Luxembourg
- MLOps
website: https://fmind.dev/
---
