---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Meteoro Minerals Agentic Access
  operation_count: 7
  slug: meteoro-io-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: 'Public remote MCP server (Streamable HTTP, no login, read only) exposing the same seven tools as the REST API: catalog search, technical data sheets, standards, coverage, legality, site Q&A and WhatsA'
  name: Meteoro Minerals MCP Server
  slug: meteoro-minerals-mcp-server
- baseURL: https://fsuayuqxuncsamfyayrt.supabase.co/functions/v1/meteoro-agent-api
  baseurl_source: declared
  description: The meteoro API from Meteoro Minerals, for meteoro.
  name: Meteoro Minerals Meteoro API
  slug: meteoro-io-meteoro-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/meteoro-io/agentic-access/meteoro-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/meteoro-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/meteoro-io/rate-limits/meteoro-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/meteoro-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/meteoro-io/rules/meteoro-io-rules.yml
  title: ''
  type: Spectral
  url: rules/meteoro-io-rules.yml
- group: design
  href: https://artifacts.apis.io/meteoro-io/vocabulary/meteoro-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/meteoro-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/meteoro-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/meteoro-io/conventions/meteoro-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/meteoro-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/meteoro-io/security/meteoro-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/meteoro-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/meteoro-io/authentication/meteoro-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/meteoro-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/meteoro-io/errors/meteoro-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/meteoro-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/meteoro-io/conformance/meteoro-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/meteoro-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/meteoro-io/llms/meteoro-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meteoro-io-llms.txt
- group: other
  href: https://artifacts.apis.io/meteoro-io/a2a/meteoro-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/meteoro-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/meteoro-io/mcp/meteoro-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/meteoro-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/meteoro-io/well-known/meteoro-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/meteoro-io-security.txt
- group: auth
  href: https://artifacts.apis.io/meteoro-io/well-known/meteoro-io-meteoro-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/meteoro-io-meteoro-security.txt
- group: agent
  href: https://artifacts.apis.io/meteoro-io/well-known/meteoro-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/meteoro-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/meteoro-io/hosts/meteoro-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/meteoro-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/meteoro-io/integrations/meteoro-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/meteoro-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/meteoro-io/vendors/meteoro-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/meteoro-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.meteoro.io/
- group: auth
  href: https://artifacts.apis.io/meteoro-io/security/meteoro-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/meteoro-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/meteoro-io/security/meteoro-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meteoro-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.meteoro.io/en/agents
- group: start
  title: ''
  type: GettingStarted
  url: https://www.meteoro.io/agentes
- group: operate
  title: ''
  type: Support
  url: https://www.meteoro.io/en/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.meteoro.io/terminos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.meteoro.io/privacidad
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.meteoro.io/privacidad
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.meteoro.io/privacidad
created: '2026-12-25'
description: 'Meteoro Minerals (METEORO S.A.S., NIT 901.663.747-6) is a Colombian physical trading and supply company for construction minerals - aggregates, granular road and earthwork materials, recycled construction waste for roads, clinker, limestone, gypsum, slag, pozzolan, silica sand, coal and coke - delivering in Bogota, Cundinamarca, Meta and Tolima. It publishes a public, read-only, no-login agent surface: a remote MCP server and a matching REST API (OpenAPI 3.1) for catalog search, technical data sheets, road and concrete standards, delivery coverage, supplier legality (RUCOM, ISO certificates) and a pre-filled WhatsApp contact for a firm offer. It takes no orders and publishes no prices.'
image: https://www.meteoro.io/og/meteoro-es.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.meteoro.io; 7 tools listed.
  name: Meteoro Minerals MCP server
  slug: meteoro-minerals-mcp-server
modified: '2026-12-25'
name: Meteoro Minerals
nav: Providers
network: true
overview: 'Meteoro Minerals publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Meteoro API, and 1 more. Tagged areas include Company, Mining, Construction Materials, Aggregates, and Colombia.


  The Meteoro Minerals catalog on APIs.io includes 1 Spectral governance ruleset.


  Meteoro Minerals'' developer surface includes authentication, documentation, getting-started guide, support, and 25 more developer resources.'
plans:
- name: Meteoro Minerals Plans Pricing
  plan_count: 0
  slug: meteoro-io-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: Meteoro Minerals Rate Limits
  slug: meteoro-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Meteoro Minerals API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: meteoro-io-rules
score:
  band: developing
  composite: 45.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.64
      facet: regulatory
      mean: 15.1
      score: 39.4
      weight: 0.15
    base: 41.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.15
  coverage:
    artifact_dirs: 21
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 61.8
    developer_ergonomics: 39.0
    discoverability: 85.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Meteoro Minerals Authentication
  slug: meteoro-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Meteoro Minerals Domain Security
  slug: meteoro-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Meteoro Minerals Vulnerability Disclosure
  slug: meteoro-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: meteoro-io-prepare-a-firm-offer-request
  slug: meteoro-io-prepare-a-firm-offer-request
  url: https://artifacts.apis.io/meteoro-io/skills/meteoro-io-prepare-a-firm-offer-request.md
- name: meteoro-io-vet-a-material-supplier
  slug: meteoro-io-vet-a-material-supplier
  url: https://artifacts.apis.io/meteoro-io/skills/meteoro-io-vet-a-material-supplier.md
slug: meteoro-io
tags:
- Company
- Mining
- Construction Materials
- Aggregates
- Colombia
- MCP
- Agents
- Read Only
website: https://www.meteoro.io/
---
