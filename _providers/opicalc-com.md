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
    agent_skills: false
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
    mcp_registry_listing: listed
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: OpiCalc Agentic Access
  operation_count: 21
  slug: opicalc-com-agentic-access
  summary_line: 21 operations · 7 acting
api_count: 1
apis:
- baseURL: https://www.opicalc.com/api/v1
  baseurl_source: declared
  description: Server-side clinical calculators, verified drug monographs, drug interaction screening, clinical guideline search and quantitative imaging computations, authenticated with an API key.
  name: OpiCalc Clinical & Drug API
  slug: opicalc-clinical-drug-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/opicalc-com/agentic-access/opicalc-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opicalc-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/opicalc-com/rate-limits/opicalc-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opicalc-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/opicalc-com/plans/opicalc-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opicalc-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/opicalc-com/rules/opicalc-com-rules.yml
  title: ''
  type: Spectral
  url: rules/opicalc-com-rules.yml
- group: design
  href: https://artifacts.apis.io/opicalc-com/vocabulary/opicalc-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/opicalc-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/opicalc-com/conventions/opicalc-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/opicalc-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/opicalc-com/sandbox/opicalc-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/opicalc-com-sandbox.yml
- group: design
  href: https://artifacts.apis.io/opicalc-com/errors/opicalc-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opicalc-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opicalc-com/conformance/opicalc-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opicalc-com-conformance.yml
- group: build
  href: https://artifacts.apis.io/opicalc-com/mcp/opicalc-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/opicalc-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/opicalc-com/mcp/opicalc-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/opicalc-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/opicalc-com/well-known/opicalc-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opicalc-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/opicalc-com/hosts/opicalc-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opicalc-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/opicalc-com/vendors/opicalc-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/opicalc-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/opicalc-com/packages/opicalc-com-packages.yml
  title: ''
  type: SDKs
  url: packages/opicalc-com-packages.yml
- group: build
  href: https://artifacts.apis.io/opicalc-com/packages/opicalc-com-packages.yml
  title: ''
  type: Packages
  url: packages/opicalc-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/opicalc-com/authentication/opicalc-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opicalc-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/opicalc-com/security/opicalc-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opicalc-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.opicalc.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.opicalc.com/developers/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.opicalc.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://www.opicalc.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.opicalc.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.opicalc.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.opicalc.com/contact
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/jjingofarouk/opicalc-js
- group: other
  title: ''
  type: X
  url: https://twitter.com/opicalc
created: '2026-12-18'
description: OpiCalc is a clinical reference platform offering medical calculators, drug monographs, drug interaction checking and clinical guidelines. Its Clinical & Drug API exposes server-side clinical calculators, structured drug data, interaction screening, guideline search and quantitative imaging tools over REST, with official JavaScript and Python SDKs and a local MCP server for AI agents. API keys are issued through the OpiCalc developer portal.
image: https://www.opicalc.com/images/opicalc-api-og.png
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 9 tools listed.
  name: OpiCalc MCP Server
  slug: opicalc-mcp-server
modified: '2026-12-18'
name: OpiCalc
nav: Providers
network: true
overview: 'OpiCalc publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Clinical & Drug API. Tagged areas include Company, Healthcare, Clinical Decision Support, Drugs, and Drug Interactions.


  The OpiCalc catalog on APIs.io includes 1 Spectral governance ruleset.


  OpiCalc''s developer surface includes sandbox, authentication, documentation, pricing, support, and 22 more developer resources.'
plans:
- name: OpiCalc Plans Pricing
  plan_count: 4
  slug: opicalc-com-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 4
  name: OpiCalc Rate Limits
  slug: opicalc-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: OpiCalc API Rules
  rule_count: 58
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 7
  slug: opicalc-com-rules
score:
  band: developing
  composite: 49.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.64
      facet: regulatory
      mean: 12.1
      score: 16.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.49
  coverage:
    artifact_dirs: 19
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 64.4
    developer_ergonomics: 48.8
    discoverability: 65.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: OpiCalc Authentication
  slug: opicalc-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: OpiCalc Domain Security
  slug: opicalc-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: opicalc-com
tags:
- Company
- Healthcare
- Clinical Decision Support
- Drugs
- Drug Interactions
- Medical Calculators
- Clinical Guidelines
website: https://www.opicalc.com
---
