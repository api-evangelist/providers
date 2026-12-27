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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 46.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Model Price Watch Agentic Access
  operation_count: 10
  slug: modelpricewatch-com-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- baseURL: https://modelpricewatch.com/api/v1
  baseurl_source: declared
  description: 'Read-only JSON feeds for verified LLM API token pricing: models, providers, benchmarks, price history, price index and changelog, free with attribution and higher limits via API key.'
  name: Model Price Watch API
  slug: model-price-watch-api
artifact_total: 15
common:
- group: operate
  href: https://artifacts.apis.io/modelpricewatch-com/rate-limits/modelpricewatch-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/modelpricewatch-com-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/modelpricewatch-com/agentic-access/modelpricewatch-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/modelpricewatch-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/modelpricewatch-com/rules/modelpricewatch-com-rules.yml
  title: ''
  type: Spectral
  url: rules/modelpricewatch-com-rules.yml
- group: design
  href: https://artifacts.apis.io/modelpricewatch-com/json-ld/modelpricewatch-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/modelpricewatch-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/modelpricewatch-com/vocabulary/modelpricewatch-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/modelpricewatch-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/modelpricewatch-com/data-model/modelpricewatch-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/modelpricewatch-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/modelpricewatch-com/security/modelpricewatch-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/modelpricewatch-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/modelpricewatch-com/errors/modelpricewatch-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/modelpricewatch-com-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/modelpricewatch-com/well-known/modelpricewatch-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/modelpricewatch-com-security.txt
- group: build
  href: https://artifacts.apis.io/modelpricewatch-com/integrations/modelpricewatch-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/modelpricewatch-com-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/modelpricewatch-com/authentication/modelpricewatch-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/modelpricewatch-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/modelpricewatch-com/security/modelpricewatch-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/modelpricewatch-com-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/modelpricewatch-com/plans/modelpricewatch-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/modelpricewatch-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/modelpricewatch-com/changelog/modelpricewatch-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/modelpricewatch-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/modelpricewatch-com/conformance/modelpricewatch-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/modelpricewatch-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/modelpricewatch-com/llms/modelpricewatch-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/modelpricewatch-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/modelpricewatch-com/mcp/modelpricewatch-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/modelpricewatch-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/modelpricewatch-com/well-known/modelpricewatch-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/modelpricewatch-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/modelpricewatch-com/hosts/modelpricewatch-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/modelpricewatch-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/modelpricewatch-com/vendors/modelpricewatch-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/modelpricewatch-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/modelpricewatch-com/packages/modelpricewatch-com-packages.yml
  title: ''
  type: SDKs
  url: packages/modelpricewatch-com-packages.yml
- group: build
  href: https://artifacts.apis.io/modelpricewatch-com/packages/modelpricewatch-com-packages.yml
  title: ''
  type: Packages
  url: packages/modelpricewatch-com-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://modelpricewatch.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://modelpricewatch.com/news/
- group: operate
  title: ''
  type: ChangeLog
  url: https://modelpricewatch.com/providers/ibm/changelog/
- group: auth
  href: https://artifacts.apis.io/modelpricewatch-com/security/modelpricewatch-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modelpricewatch-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://modelpricewatch.com/
- group: other
  href: https://artifacts.apis.io/modelpricewatch-com/privacy/modelpricewatch-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/modelpricewatch-com-privacy-policy.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://modelpricewatch.com/api-pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://modelpricewatch.com/api/
created: '2026-10-30'
description: Model Price Watch provides a neutral, verified reference for LLM API pricing, tracking live token prices, context windows, benchmarks, and price history for hundreds of models across dozens of providers. The site offers a sortable table, detailed model pages, and an API for programmatic access to pricing data, aiming to help developers compare and choose LLM services efficiently.
image: https://modelpricewatch.com/og-default.png
json_schemas:
- name: Envelope
  property_count: 3
  slug: modelpricewatch-com-envelope
- name: Health
  property_count: 4
  slug: modelpricewatch-com-health
- name: ModelCollection
  property_count: 3
  slug: modelpricewatch-com-model-collection
- name: PriceIndex
  property_count: 11
  slug: modelpricewatch-com-price-index
- name: Stats
  property_count: 9
  slug: modelpricewatch-com-stats
jsonld:
- class_count: 6
  name: Modelpricewatch Com Context
  property_count: 54
  slug: modelpricewatch-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at modelpricewatch.com.
  name: Model Price Watch MCP Server
  slug: modelpricewatch-com-mcp-yml
modified: '2026-12-03'
name: Model Price Watch
nav: Providers
network: true
overview: 'Model Price Watch publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, LLM, Pricing, Data, and Artificial Intelligence.


  The Model Price Watch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Model Price Watch''s developer surface includes authentication, changelog, pricing, documentation, and 26 more developer resources.'
plans:
- name: Model Price Watch Plans Pricing
  plan_count: 4
  slug: modelpricewatch-com-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 2
  name: Model Price Watch Rate Limits
  slug: modelpricewatch-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Model Price Watch API Rules
  rule_count: 63
  severity_counts:
    error: 56
    hint: 0
    info: 3
    warn: 4
  slug: modelpricewatch-com-rules
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 15.1
      score: 26.4
      weight: 0.15
    base: 52.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.19
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 35.6
    contract_quality: 73.5
    developer_ergonomics: 27.9
    discoverability: 93.3
    operational_transparency: 42.9
  previous_composite: 54.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/modelpricewatch-com/modelpricewatch-com-2026-11-03T135741.png
security:
- kind: authentication
  name: Model Price Watch Authentication
  slug: modelpricewatch-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Model Price Watch Domain Security
  slug: modelpricewatch-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Model Price Watch Vulnerability Disclosure
  slug: modelpricewatch-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: modelpricewatch-com
tags:
- Company
- LLM
- Pricing
- Data
- Artificial Intelligence
website: https://modelpricewatch.com/
---
