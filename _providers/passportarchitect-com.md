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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Passport Architect Agentic Access
  operation_count: 16
  slug: passportarchitect-com-agentic-access
  summary_line: 16 operations · 1 acting
api_count: 1
apis:
- description: Free, read-only Model Context Protocol server exposing Passport Architect's country-intelligence, residency-programme and tax-indicator data for AI assistants. No account or API key required. The prod
  name: Passport Architect MCP
  slug: passport-architect-mcp
- baseURL: https://api.passportarchitect.com
  baseurl_source: declared
  description: The Countries API from Passport Architect, for countries.
  name: Passport Architect Countries API
  slug: passportarchitect-com-countries-api
- baseURL: https://api.passportarchitect.com
  baseurl_source: declared
  description: The Indicators API from Passport Architect, for indicators.
  name: Passport Architect Indicators API
  slug: passportarchitect-com-indicators-api
- baseURL: https://api.passportarchitect.com
  baseurl_source: declared
  description: The Matrix API from Passport Architect, for matrix.
  name: Passport Architect Matrix API
  slug: passportarchitect-com-matrix-api
- baseURL: https://api.passportarchitect.com
  baseurl_source: declared
  description: The Programmes API from Passport Architect, for programmes.
  name: Passport Architect Programmes API
  slug: passportarchitect-com-programmes-api
- baseURL: https://api.passportarchitect.com
  baseurl_source: declared
  description: The Scores API from Passport Architect, for scores.
  name: Passport Architect Scores API
  slug: passportarchitect-com-scores-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/passportarchitect-com/agentic-access/passportarchitect-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/passportarchitect-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/passportarchitect-com/rate-limits/passportarchitect-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/passportarchitect-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/passportarchitect-com/plans/passportarchitect-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/passportarchitect-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/passportarchitect-com/rules/passportarchitect-com-rules.yml
  title: ''
  type: Spectral
  url: rules/passportarchitect-com-rules.yml
- group: design
  href: https://artifacts.apis.io/passportarchitect-com/json-ld/passportarchitect-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/passportarchitect-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/passportarchitect-com/vocabulary/passportarchitect-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/passportarchitect-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/passportarchitect-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/passportarchitect-com/data-model/passportarchitect-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/passportarchitect-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/passportarchitect-com/conventions/passportarchitect-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/passportarchitect-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/passportarchitect-com/sandbox/passportarchitect-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/passportarchitect-com-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/passportarchitect-com/lifecycle/passportarchitect-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/passportarchitect-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/passportarchitect-com/lifecycle/passportarchitect-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/passportarchitect-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/passportarchitect-com/errors/passportarchitect-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/passportarchitect-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/passportarchitect-com/conformance/passportarchitect-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/passportarchitect-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/passportarchitect-com/overlays/passportarchitect-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/passportarchitect-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/passportarchitect-com/llms/passportarchitect-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/passportarchitect-com-llms.txt
- group: build
  href: https://artifacts.apis.io/passportarchitect-com/mcp/passportarchitect-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/passportarchitect-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/passportarchitect-com/mcp/passportarchitect-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/passportarchitect-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/passportarchitect-com/hosts/passportarchitect-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/passportarchitect-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/passportarchitect-com/integrations/passportarchitect-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/passportarchitect-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/passportarchitect-com/vendors/passportarchitect-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/passportarchitect-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.passportarchitect.com/insights/registered-is-not-the-same-as-registrable.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.passportarchitect.com</code
- group: auth
  href: https://artifacts.apis.io/passportarchitect-com/authentication/passportarchitect-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/passportarchitect-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/passportarchitect-com/security/passportarchitect-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/passportarchitect-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.passportarchitect.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.passportarchitect.com/ai-connector.html
- group: docs
  title: ''
  type: APIReference
  url: https://www.passportarchitect.com/data-api.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.passportarchitect.com/pricing.html
- group: company
  title: ''
  type: Blog
  url: https://www.passportarchitect.com/insights.html
- group: operate
  title: ''
  type: Support
  url: https://www.passportarchitect.com/contact.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.passportarchitect.com/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.passportarchitect.com/terms.html
created: '2026-12-24'
description: Passport Architect is a privately held U.S. company (Passport Architect LLC) that helps people plan a move abroad, covering second citizenship and residency, tax residency and the cost of living across the countries and territories it supports. It publishes a read-only Data API and a free, no-sign-in Model Context Protocol server that expose its country intelligence, residency-programme and tax-indicator data for developer and AI-assistant research and planning. Nothing the service returns is legal, tax or immigration advice; regulated work is carried out by qualified specialists when engaged separately.
image: https://www.passportarchitect.com/og-image.png
json_schemas:
- name: Programme
  property_count: 16
  slug: passportarchitect-com-programme
jsonld:
- class_count: 4
  name: Passportarchitect Com Context
  property_count: 32
  slug: passportarchitect-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.passportarchitect.com over streamable HTTP; 9 tools listed.
  name: Passport Architect MCP Server
  slug: passport-architect
modified: '2026-12-24'
name: Passport Architect
nav: Providers
network: true
overview: 'Passport Architect publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Countries API, Indicators API, Matrix API, and 3 more. Tagged areas include Relocation, Citizenship, Residency, Immigration, and Tax.


  The Passport Architect catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Passport Architect''s developer surface includes sandbox, signup flow, authentication, documentation, API reference, pricing, engineering blog, and 26 more developer resources.'
plans:
- name: Passport Architect Plans Pricing
  plan_count: 4
  slug: passportarchitect-com-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 6
  name: Passport Architect Rate Limits
  slug: passportarchitect-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Passport Architect API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: passportarchitect-com-rules
score:
  band: strong
  composite: 56.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.74
  coverage:
    artifact_dirs: 28
    catalog_earned: 80.2
    catalog_earned_first_party: 24.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 70.3
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 35.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Passport Architect Authentication
  slug: passportarchitect-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Passport Architect Domain Security
  slug: passportarchitect-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: compare-countries
  slug: passportarchitect-com-compare-countries
  url: https://artifacts.apis.io/passportarchitect-com/skills/passportarchitect-com-compare-countries.md
- name: find-residency-and-citizenship-routes
  slug: passportarchitect-com-find-residency-and-citizenship-routes
  url: https://artifacts.apis.io/passportarchitect-com/skills/passportarchitect-com-find-residency-and-citizenship-routes.md
- name: profile-a-country
  slug: passportarchitect-com-profile-a-country
  url: https://artifacts.apis.io/passportarchitect-com/skills/passportarchitect-com-profile-a-country.md
- name: recommend-countries-for-a-user
  slug: passportarchitect-com-recommend-countries-for-a-user
  url: https://artifacts.apis.io/passportarchitect-com/skills/passportarchitect-com-recommend-countries-for-a-user.md
slug: passportarchitect-com
tags:
- Relocation
- Citizenship
- Residency
- Immigration
- Tax
- Country Intelligence
- MCP
- Data API
- Mobility
website: https://www.passportarchitect.com
---
