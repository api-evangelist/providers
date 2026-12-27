---
access_model:
  confidence: high
  label: Freemium, self-serve trial key
  onboarding: self-serve
  pricing: freemium
  public: true
  source:
  - https://blackflagalert.com/developers
  - https://blackflagalert.com/pricing
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Black Flag Alert Agentic Access
  operation_count: 7
  slug: blackflagalert-com-agentic-access
  summary_line: 7 operations · 2 acting
api_count: 2
apis:
- description: Open API v2 for Black Flag Alert providing company credit risk data.
  name: Black Flag Alert API
  slug: black-flag-alert-api
- description: Remote Streamable HTTP MCP server exposing company search, R-Score profiles, risk narratives, contacts, batch enrichment and usage to AI agents; also packaged on PyPI as bfa-mcp.
  name: Black Flag Alert MCP Server
  slug: mcp-server
- baseURL: https://blackflagalert.com
  baseurl_source: declared
  description: Open API v2 for England & Wales company credit risk - R-Score, risk narrative, verified contacts, batch enrichment and usage, with a self-serve trial key.
  name: Black Flag Alert Open API
  slug: blackflagalert-com-open-api-api
artifact_total: 15
common:
- group: auth
  href: https://artifacts.apis.io/blackflagalert-com/authentication/blackflagalert-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blackflagalert-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/blackflagalert-com/scopes/blackflagalert-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/blackflagalert-com-scopes.yml
- group: build
  href: https://artifacts.apis.io/blackflagalert-com/packages/blackflagalert-com-packages.yml
  title: ''
  type: SDKs
  url: packages/blackflagalert-com-packages.yml
- group: build
  href: https://artifacts.apis.io/blackflagalert-com/packages/blackflagalert-com-packages.yml
  title: ''
  type: Packages
  url: packages/blackflagalert-com-packages.yml
- group: agent
  href: https://artifacts.apis.io/blackflagalert-com/agentic-access/blackflagalert-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blackflagalert-com-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/blackflagalert-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/blackflagalert-com/overlays/blackflagalert-com-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/blackflagalert-com-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/blackflagalert-com/well-known/blackflagalert-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blackflagalert-com-well-known.yml
- group: build
  href: https://artifacts.apis.io/blackflagalert-com/integrations/blackflagalert-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/blackflagalert-com-integration-edges.yml
- group: docs
  title: ''
  type: OpenAPI
  url: https://blackflagalert.com/openapi.json
- group: agent
  title: ''
  type: MCP
  url: https://blackflagalert.com/.well-known/mcp.json
- group: agent
  title: ''
  type: MCPServerCard
  url: https://blackflagalert.com/.well-known/mcp/server-card.json
- group: other
  title: ''
  type: AgentCard
  url: https://blackflagalert.com/.well-known/agent-card.json
- group: auth
  title: ''
  type: OAuthProtectedResource
  url: https://blackflagalert.com/.well-known/oauth-protected-resource
- group: agent
  title: ''
  type: LLMsTxt
  url: https://blackflagalert.com/llms.txt
- group: other
  title: ''
  type: Methodology
  url: https://blackflagalert.com/methodology
- group: operate
  title: ''
  type: Status
  url: https://blackflagalert.com/health
- group: build
  title: ''
  type: GitHub
  url: https://github.com/lorquaid/black-flag-alert-mcp
- group: commercial
  href: https://artifacts.apis.io/blackflagalert-com/plans/blackflagalert-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blackflagalert-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/blackflagalert-com/rules/blackflagalert-com-rules.yml
  title: ''
  type: Spectral
  url: rules/blackflagalert-com-rules.yml
- group: design
  href: https://artifacts.apis.io/blackflagalert-com/json-ld/blackflagalert-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/blackflagalert-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/blackflagalert-com/vocabulary/blackflagalert-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/blackflagalert-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/blackflagalert-com/data-model/blackflagalert-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blackflagalert-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/blackflagalert-com/errors/blackflagalert-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blackflagalert-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blackflagalert-com/conformance/blackflagalert-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blackflagalert-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/blackflagalert-com/llms/blackflagalert-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blackflagalert-com-llms.txt
- group: other
  href: https://artifacts.apis.io/blackflagalert-com/hosts/blackflagalert-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blackflagalert-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/blackflagalert-com/vendors/blackflagalert-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blackflagalert-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blackflagalert.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blackflagalert.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://blackflagalert.com/pricing
- group: start
  title: ''
  type: Login
  url: https://blackflagalert.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://blackflagalert.com/guides
- group: docs
  title: ''
  type: APIReference
  url: https://blackflagalert.com/developers
- group: auth
  href: https://artifacts.apis.io/blackflagalert-com/security/blackflagalert-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blackflagalert-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blackflagalert.com/
- group: commercial
  href: https://artifacts.apis.io/blackflagalert-com/terms/blackflagalert-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blackflagalert-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blackflagalert-com/privacy/blackflagalert-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blackflagalert-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blackflagalert-com/eligibility/blackflagalert-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blackflagalert-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/blackflagalert-com/ai-preferences/blackflagalert-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/blackflagalert-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/blackflagalert-com/data-license/blackflagalert-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blackflagalert-com-data-license.yml
- group: start
  title: ''
  type: SignUp
  url: https://blackflagalert.com/developers
- group: start
  title: ''
  type: DeveloperPortal
  url: https://blackflagalert.com/developers
created: '2026-11-02'
description: Black Flag Alert provides free credit checks for UK companies using primary public records. Operated by Plainview Ventures Limited, it computes an in-house R-Score (0-100) from filed accounts, filing behaviour, charges, court judgments and winding-up petitions, covering around 5.1 million companies in England & Wales, about 3.64 million of them R-Scored. The web product is freemium and free to use; the Open API v2 and the remote MCP server offer a self-serve trial key via POST /api/v2/signup with no card, plus paid tiers for higher-volume programmatic access.
image: https://blackflagalert.com/logo.png
json_schemas:
- name: BatchRequest
  property_count: 1
  slug: blackflagalert-com-batch-request
- name: SignupRequest
  property_count: 2
  slug: blackflagalert-com-signup-request
jsonld:
- class_count: 4
  name: Blackflagalert Com Context
  property_count: 9
  slug: blackflagalert-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at blackflagalert.com over streamable HTTP requiring OAuth; 6 tools listed.
  name: Black Flag Alert MCP Server
  slug: black-flag-alert-mcp-server
modified: '2026-12-07'
name: Black Flag Alert
nav: Providers
network: true
overview: 'Black Flag Alert publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Open API, and 2 more. Tagged areas include Credit Intelligence, Company Data, Risk Scoring, UK Companies, and Financial Services.


  The Black Flag Alert catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Black Flag Alert''s developer surface includes authentication, status page, GitHub presence, pricing, documentation, API reference, signup flow, and 36 more developer resources.'
plans:
- name: Black Flag Alert Plans Pricing
  plan_count: 3
  slug: blackflagalert-com-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Black Flag Alert API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: blackflagalert-com-rules
scopes:
- name: Black Flag Alert Scopes
  scope_count: 4
  slug: blackflagalert-com-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.17
  coverage:
    artifact_dirs: 32
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 66.7
    developer_ergonomics: 45.9
    discoverability: 81.7
    operational_transparency: 4.8
  previous_composite: 54.2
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
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Black Flag Alert Authentication
  slug: blackflagalert-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Black Flag Alert Domain Security
  slug: blackflagalert-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: blackflagalert-com-register-and-fetch-company-data
  slug: blackflagalert-com-register-and-fetch-company-data
  url: https://artifacts.apis.io/blackflagalert-com/skills/blackflagalert-com-register-and-fetch-company-data.md
- name: usage
  slug: blackflagalert-com-usage-skill
  url: https://artifacts.apis.io/blackflagalert-com/skills/blackflagalert-com-usage-skill.md
slug: blackflagalert-com
tags:
- Credit Intelligence
- Company Data
- Risk Scoring
- UK Companies
- Financial Services
website: https://blackflagalert.com/
---
