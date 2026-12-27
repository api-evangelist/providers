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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Paramount Loan Services Agentic Access
  operation_count: 6
  slug: paramountls-com-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- baseURL: https://paramountls.com/api/v1
  baseurl_source: declared
  description: Filing a 1003.
  name: Paramount Loan Services Applications API
  slug: paramountls-com-applications-api
- baseURL: https://paramountls.com/api/v1
  baseurl_source: declared
  description: Schema, programs and company details.
  name: Paramount Loan Services Reference API
  slug: paramountls-com-reference-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/paramountls-com/agentic-access/paramountls-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paramountls-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/paramountls-com/rules/paramountls-com-rules.yml
  title: ''
  type: Spectral
  url: rules/paramountls-com-rules.yml
- group: design
  href: https://artifacts.apis.io/paramountls-com/vocabulary/paramountls-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/paramountls-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/paramountls-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/paramountls-com/conventions/paramountls-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/paramountls-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/paramountls-com/conventions/paramountls-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/paramountls-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/paramountls-com/errors/paramountls-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paramountls-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/paramountls-com/conformance/paramountls-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paramountls-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/paramountls-com/llms/paramountls-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paramountls-com-llms.txt
- group: other
  href: https://artifacts.apis.io/paramountls-com/a2a/paramountls-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/paramountls-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/paramountls-com/mcp/paramountls-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/paramountls-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/paramountls-com/well-known/paramountls-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paramountls-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/paramountls-com/hosts/paramountls-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paramountls-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/paramountls-com/vendors/paramountls-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paramountls-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/paramountls-com/security/paramountls-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paramountls-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paramountls.com/
- group: docs
  title: ''
  type: Documentation
  url: https://paramountls.com/api.html
- group: docs
  title: ''
  type: APIReference
  url: https://paramountls.com/openapi.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paramountls.com/privacy-policy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://paramountls.com/terms-conditions.html
created: '2026-11-20'
description: Paramount Loan Services, based in Glendale, California since 2006, offers a wide range of mortgage solutions including FHA, hard money, construction, and commercial loans. They provide a Loan Application API for AI agents to submit full Form 1003 requests without prior signup, enabling licensed loan officers to process applications. The company emphasizes personalized service, innovative tools, and a commitment to simplifying homeownership for first‑time buyers and seasoned investors alike.
image: https://paramountls.com/images/office-photo-main.webp
layout: provider
mcp_servers:
- description: Remote MCP server at paramountls.com.
  name: Paramount Loan Services MCP Server
  slug: paramountls-com-mcp-yml
modified: '2026-11-20'
name: Paramount Loan Services
nav: Providers
network: true
overview: 'Paramount Loan Services publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Applications API and Reference API. Tagged areas include Mortgage, Loan Services, AI Agents, Glendale, and Real Estate.


  The Paramount Loan Services catalog on APIs.io includes 1 Spectral governance ruleset.


  Paramount Loan Services'' developer surface includes documentation, API reference, and 18 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Paramount Loan Services API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: paramountls-com-rules
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.57
  coverage:
    artifact_dirs: 19
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 48.7
    developer_ergonomics: 22.6
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Paramount Loan Services Domain Security
  slug: paramountls-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: paramountls-com
tags:
- Mortgage
- Loan Services
- AI Agents
- Glendale
- Real Estate
website: https://paramountls.com/
---
