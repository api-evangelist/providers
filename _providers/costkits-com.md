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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: CostKits Agentic Access
  operation_count: 19
  slug: costkits-com-agentic-access
  summary_line: 19 operations · 1 acting
api_count: 1
apis:
- description: Free, keyless remote MCP server (streamable HTTP) that lets AI assistants answer procedure cost, patient liability, facility, coverage-rule and financial-assistance questions from hospital price trans
  name: CostKits MCP Server
  slug: costkits-mcp-server
- baseURL: https://api.costkits.com
  baseurl_source: declared
  description: The Bill Analysis API from CostKits — 1 operation(s) for bill analysis.
  name: CostKits Bill Analysis API
  slug: costkits-com-bill-analysis-api
- baseURL: https://api.costkits.com
  baseurl_source: declared
  description: The Cost Estimation API from CostKits — 3 operation(s) for cost estimation.
  name: CostKits Cost Estimation API
  slug: costkits-com-cost-estimation-api
- baseURL: https://api.costkits.com
  baseurl_source: declared
  description: The Coverage Rules API from CostKits — 7 operation(s) for coverage rules.
  name: CostKits Coverage Rules API
  slug: costkits-com-coverage-rules-api
- baseURL: https://api.costkits.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Demo API from CostKits — 1 operation(s) for demo.
  name: CostKits Demo API
  slug: costkits-com-demo-api
- baseURL: https://api.costkits.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Procedure Ontology API from CostKits — 5 operation(s) for procedure ontology.
  name: CostKits Procedure Ontology API
  slug: costkits-com-procedure-ontology-api
- baseURL: https://api.costkits.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Provider Graph API from CostKits — 2 operation(s) for provider graph.
  name: CostKits Provider Graph API
  slug: costkits-com-provider-graph-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/costkits-com/agentic-access/costkits-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/costkits-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/costkits-com/rate-limits/costkits-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/costkits-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/costkits-com/plans/costkits-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/costkits-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/costkits-com/rules/costkits-com-rules.yml
  title: ''
  type: Spectral
  url: rules/costkits-com-rules.yml
- group: design
  href: https://artifacts.apis.io/costkits-com/vocabulary/costkits-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/costkits-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/costkits-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/costkits-com/changelog/costkits-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/costkits-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/costkits-com/conventions/costkits-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/costkits-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/costkits-com/conventions/costkits-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/costkits-com-conventions.yml
- group: operate
  href: https://artifacts.apis.io/costkits-com/lifecycle/costkits-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/costkits-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/costkits-com/lifecycle/costkits-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/costkits-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/costkits-com/errors/costkits-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/costkits-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/costkits-com/conformance/costkits-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/costkits-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/costkits-com/overlays/costkits-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/costkits-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/costkits-com/llms/costkits-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/costkits-com-llms.txt
- group: build
  href: https://artifacts.apis.io/costkits-com/mcp/costkits-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/costkits-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/costkits-com/mcp/costkits-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/costkits-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/costkits-com/well-known/costkits-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/costkits-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/costkits-com/hosts/costkits-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/costkits-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/costkits-com/vendors/costkits-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/costkits-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/costkits-com/packages/costkits-com-packages.yml
  title: ''
  type: SDKs
  url: packages/costkits-com-packages.yml
- group: build
  href: https://artifacts.apis.io/costkits-com/packages/costkits-com-packages.yml
  title: ''
  type: Packages
  url: packages/costkits-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/costkits-com/authentication/costkits-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/costkits-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/costkits-com/security/costkits-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/costkits-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.costkits.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.costkits.com/agents/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.costkits.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://www.costkits.com/help/
- group: start
  title: ''
  type: Login
  url: https://app.costkits.com/signin/
- group: company
  title: ''
  type: Blog
  url: https://www.costkits.com/learn/
- group: company
  title: ''
  type: Newsroom
  url: https://www.costkits.com/press/
- group: company
  title: ''
  type: About
  url: https://www.costkits.com/about/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/costkits
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.costkits.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.costkits.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/costkits-com/terms/costkits-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/costkits-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/costkits-com/privacy/costkits-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/costkits-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/costkits-com/eligibility/costkits-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/costkits-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/costkits-com/data-license/costkits-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/costkits-com-data-license.yml
created: '2026-11-04'
description: CostKits is a U.S. healthcare cost-planning platform for families and family caregivers, built by healthcare actuary John Caruso (FSA, MAAA). It helps people managing their own or someone else's medical bills catch billing errors, compare bills against their Explanation of Benefits (EOB), track costs, and estimate procedure prices by state using hospital price transparency and CMS data. It offers a free bill checker, a $29 single-bill review and a $15/month family membership, and publishes a free, keyless remote MCP server (https://mcp.costkits.com/mcp, also an npm shim @costkits/costkits-mcp) for AI assistants; it no longer issues developer API keys.
image: https://www.costkits.com/og-forecast.webp
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.costkits.com over streamable HTTP; 13 tools listed.
  name: CostKits MCP Server
  slug: costkits-com-mcp-yml
modified: '2026-11-04'
name: CostKits
nav: Providers
network: true
overview: 'CostKits publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Bill Analysis API, Cost Estimation API, Coverage Rules API, and 4 more. Tagged areas include Company, Healthcare, Medical Billing, Healthcare Costs, and Price Transparency.


  The CostKits catalog on APIs.io includes 1 Spectral governance ruleset.


  CostKits'' developer surface includes changelog, authentication, documentation, pricing, support, engineering blog, and 33 more developer resources.'
plans:
- name: CostKits Plans Pricing
  plan_count: 3
  slug: costkits-com-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 6
  name: CostKits Rate Limits
  slug: costkits-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: CostKits API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: costkits-com-rules
score:
  band: strong
  composite: 55.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 12.1
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.86
  coverage:
    artifact_dirs: 31
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 55.0
    developer_ergonomics: 41.3
    discoverability: 76.7
    operational_transparency: 54.8
  previous_composite: 55.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CostKits Authentication
  slug: costkits-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: CostKits Domain Security
  slug: costkits-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: check-insurance-coverage-rules
  slug: costkits-com-check-insurance-coverage-rules
  url: https://artifacts.apis.io/costkits-com/skills/costkits-com-check-insurance-coverage-rules.md
- name: estimate-out-of-pocket-cost
  slug: costkits-com-estimate-out-of-pocket-cost
  url: https://artifacts.apis.io/costkits-com/skills/costkits-com-estimate-out-of-pocket-cost.md
- name: find-facilities-for-a-procedure
  slug: costkits-com-find-facilities-for-a-procedure
  url: https://artifacts.apis.io/costkits-com/skills/costkits-com-find-facilities-for-a-procedure.md
slug: costkits-com
tags:
- Company
- Healthcare
- Medical Billing
- Healthcare Costs
- Price Transparency
- Caregivers
- Insurance
- MCP
website: https://www.costkits.com/
---
