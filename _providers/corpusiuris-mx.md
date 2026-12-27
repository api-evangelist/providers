---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Corpus Iuris Agentic Access
  operation_count: 3
  slug: corpusiuris-mx-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: Remote MCP connector for Corpus Iuris at api.corpusiuris.mx/mcp, protected by OAuth (anonymous requests return 401 with an oauth-protected-resource document).
  name: Corpus Iuris MCP Server
  slug: corpus-iuris-mcp
- baseURL: https://corpusiuris.mx
  baseurl_source: declared
  conformant_ops: 1
  description: The Agent API from Corpus Iuris — 3 operation(s) for agent.
  name: Corpus Iuris Agent API
  slug: corpusiuris-mx-agent-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/corpusiuris-mx/agentic-access/corpusiuris-mx-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/corpusiuris-mx-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/corpusiuris-mx/rate-limits/corpusiuris-mx-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/corpusiuris-mx-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/corpusiuris-mx/plans/corpusiuris-mx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/corpusiuris-mx-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/corpusiuris-mx/rules/corpusiuris-mx-rules.yml
  title: ''
  type: Spectral
  url: rules/corpusiuris-mx-rules.yml
- group: design
  href: https://artifacts.apis.io/corpusiuris-mx/json-ld/corpusiuris-mx-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/corpusiuris-mx-context.jsonld
- group: design
  href: https://artifacts.apis.io/corpusiuris-mx/vocabulary/corpusiuris-mx-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/corpusiuris-mx-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/corpusiuris-mx/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/corpusiuris-mx/data-model/corpusiuris-mx-data-model.yml
  title: ''
  type: DataModel
  url: data-model/corpusiuris-mx-data-model.yml
- group: design
  href: https://artifacts.apis.io/corpusiuris-mx/conventions/corpusiuris-mx-conventions.yml
  title: ''
  type: Conventions
  url: conventions/corpusiuris-mx-conventions.yml
- group: auth
  href: https://artifacts.apis.io/corpusiuris-mx/scopes/corpusiuris-mx-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/corpusiuris-mx-scopes.yml
- group: design
  href: https://artifacts.apis.io/corpusiuris-mx/lifecycle/corpusiuris-mx-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/corpusiuris-mx-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/corpusiuris-mx/errors/corpusiuris-mx-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/corpusiuris-mx-problem-types.yml
- group: design
  href: https://artifacts.apis.io/corpusiuris-mx/conformance/corpusiuris-mx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/corpusiuris-mx-conformance.yml
- group: other
  href: https://artifacts.apis.io/corpusiuris-mx/overlays/corpusiuris-mx-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/corpusiuris-mx-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/corpusiuris-mx/llms/corpusiuris-mx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corpusiuris-mx-llms.txt
- group: build
  href: https://artifacts.apis.io/corpusiuris-mx/mcp/corpusiuris-mx-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/corpusiuris-mx-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/corpusiuris-mx/mcp/corpusiuris-mx-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/corpusiuris-mx-mcp.yml
- group: agent
  href: https://artifacts.apis.io/corpusiuris-mx/well-known/corpusiuris-mx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/corpusiuris-mx-well-known.yml
- group: other
  href: https://artifacts.apis.io/corpusiuris-mx/hosts/corpusiuris-mx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/corpusiuris-mx-hosts.yml
- group: build
  href: https://artifacts.apis.io/corpusiuris-mx/integrations/corpusiuris-mx-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/corpusiuris-mx-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/corpusiuris-mx/vendors/corpusiuris-mx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/corpusiuris-mx-vendors.yml
- group: auth
  href: https://artifacts.apis.io/corpusiuris-mx/authentication/corpusiuris-mx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/corpusiuris-mx-authentication.yml
- group: auth
  href: https://artifacts.apis.io/corpusiuris-mx/security/corpusiuris-mx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corpusiuris-mx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://corpusiuris.mx/
- group: docs
  title: ''
  type: Documentation
  url: https://corpusiuris.mx/agentes
- group: agent
  title: ''
  type: LLMsTxt
  url: https://corpusiuris.mx/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://corpusiuris.mx/conecta
- group: company
  title: ''
  type: About
  url: https://corpusiuris.mx/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corpusiuris.mx/terminos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corpusiuris.mx/privacidad
- group: operate
  title: ''
  type: Support
  url: mailto:contacto@corpusiuris.mx
- group: commercial
  href: https://artifacts.apis.io/corpusiuris-mx/terms/corpusiuris-mx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/corpusiuris-mx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/corpusiuris-mx/privacy/corpusiuris-mx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/corpusiuris-mx-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/corpusiuris-mx/eligibility/corpusiuris-mx-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/corpusiuris-mx-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/corpusiuris-mx/ai-preferences/corpusiuris-mx-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/corpusiuris-mx-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/corpusiuris-mx/data-license/corpusiuris-mx-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/corpusiuris-mx-data-license.yml
created: '2026-11-04'
description: Corpus Iuris (corpusiuris.mx) is a Mexican AI legal-research platform, a product of Aterasoft, for searching 6,710 Mexican federal and state laws, 311,701 SCJN tesis and jurisprudencias, and 11,708 Supreme Court (SCJN) precedents, with an AI legal assistant that cites verifiable official sources (DOF, Semanario Judicial). It offers a free REST API for AI agents (GET /api/agent/v1/search) and a native MCP connector at api.corpusiuris.mx/mcp with OAuth, plus paid 'Conecta tu IA' search plans.
image: https://corpusiuris.mx/og-image.jpg
json_schemas:
- name: Busqueda
  property_count: 10
  slug: corpusiuris-mx-busqueda
- name: Documento
  property_count: 8
  slug: corpusiuris-mx-documento
jsonld:
- class_count: 6
  name: Corpusiuris Mx Context
  property_count: 36
  slug: corpusiuris-mx-context
layout: provider
mcp_servers:
- description: Native remote MCP connector for Corpus Iuris (Mexican federal/state laws, SCJN tesis and precedents), protected by OAuth 2.0 with dynamic client registration (RFC 7591) and PKCE S256. Per the provider
  name: Corpus Iuris MCP Server
  slug: corpus-iuris-mcp-server
modified: '2026-11-04'
name: Corpus Iuris
nav: Providers
network: true
overview: 'Corpus Iuris publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Agent API, and 1 more. Tagged areas include Company, Legal, Legal Research, Artificial Intelligence, and Mexico.


  The Corpus Iuris catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Corpus Iuris'' developer surface includes authentication, documentation, pricing, support, and 32 more developer resources.'
plans:
- name: Corpus Iuris Plans Pricing
  plan_count: 4
  slug: corpusiuris-mx-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 5
  name: Corpus Iuris Rate Limits
  slug: corpusiuris-mx-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Corpus Iuris API Rules
  rule_count: 51
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 1
  slug: corpusiuris-mx-rules
scopes:
- name: Corpus Iuris Scopes
  scope_count: 2
  slug: corpusiuris-mx-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 53.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 15.1
      score: 26.0
      weight: 0.15
    base: 51.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.3
  coverage:
    artifact_dirs: 33
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 76.6
    developer_ergonomics: 27.3
    discoverability: 75.0
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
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
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Corpus Iuris Authentication
  slug: corpusiuris-mx-authentication
  summary_line: none/http/oauth2 · 4 schemes
- kind: domain-security
  name: Corpus Iuris Domain Security
  slug: corpusiuris-mx-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: corpus-stats
  slug: corpusiuris-mx-corpus-stats
  url: https://artifacts.apis.io/corpusiuris-mx/skills/corpusiuris-mx-corpus-stats.md
- name: research-mexican-law
  slug: corpusiuris-mx-research-mexican-law
  url: https://artifacts.apis.io/corpusiuris-mx/skills/corpusiuris-mx-research-mexican-law.md
slug: corpusiuris-mx
tags:
- Company
- Legal
- Legal Research
- Artificial Intelligence
- Mexico
- Jurisprudence
- MCP
- Search
website: https://corpusiuris.mx/
---
