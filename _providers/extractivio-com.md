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
  band: agent-aware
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Extractivio Agentic Access
  operation_count: 3
  slug: extractivio-com-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://www.extractivio.com
  baseurl_source: declared
  description: The Conversions API from Extractivio, for conversions.
  name: Extractivio Conversions API
  slug: extractivio-com-conversions-api
- baseURL: https://www.extractivio.com
  baseurl_source: declared
  description: The Convert API from Extractivio, for convert.
  name: Extractivio Convert API
  slug: extractivio-com-convert-api
- baseURL: https://www.extractivio.com
  baseurl_source: declared
  description: The Usage API from Extractivio, for usage.
  name: Extractivio Usage API
  slug: extractivio-com-usage-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/extractivio-com/agentic-access/extractivio-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/extractivio-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/extractivio-com/rate-limits/extractivio-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/extractivio-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/extractivio-com/plans/extractivio-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/extractivio-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/extractivio-com/rules/extractivio-com-rules.yml
  title: ''
  type: Spectral
  url: rules/extractivio-com-rules.yml
- group: design
  href: https://artifacts.apis.io/extractivio-com/json-ld/extractivio-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/extractivio-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/extractivio-com/vocabulary/extractivio-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/extractivio-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/extractivio-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/extractivio-com/data-model/extractivio-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/extractivio-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/extractivio-com/authentication/extractivio-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/extractivio-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/extractivio-com/errors/extractivio-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/extractivio-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/extractivio-com/conformance/extractivio-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/extractivio-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/extractivio-com/llms/extractivio-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/extractivio-com-llms.txt
- group: other
  href: https://artifacts.apis.io/extractivio-com/hosts/extractivio-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/extractivio-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/extractivio-com/vendors/extractivio-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/extractivio-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.extractivio.com/en/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.extractivio.com/en/terms
- group: operate
  title: ''
  type: Support
  url: https://www.extractivio.com/en/help
- group: auth
  title: ''
  type: Security
  url: https://www.extractivio.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.extractivio.com/en/privacy
- group: auth
  href: https://artifacts.apis.io/extractivio-com/security/extractivio-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/extractivio-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.extractivio.com/en
- group: docs
  title: ''
  type: Documentation
  url: https://www.extractivio.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.extractivio.com/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://www.extractivio.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.extractivio.com/en/signup
created: '2026-12-12'
description: Extractivio provides a REST API that converts PDF bank statements into various financial data formats such as Excel, CSV, QBO, Xero CSV, OFX, QFX, QIF, IIF, and JSON. The service also offers a hosted MCP server for AI agents to interact with the conversion capabilities. Documentation and SDKs are available, and a verified n8n community node enables workflow automation. Extractivio aims to simplify financial data extraction for developers and businesses.
image: https://www.extractivio.com/en/opengraph-image-1svddk?ea43a41ea53e653c
json_schemas:
- name: Conversion
  property_count: 7
  slug: extractivio-com-conversion
- name: StoredConversion
  property_count: 8
  slug: extractivio-com-stored-conversion
jsonld:
- class_count: 5
  name: Extractivio Com Context
  property_count: 17
  slug: extractivio-com-context
layout: provider
modified: '2026-12-12'
name: Extractivio
nav: Providers
network: true
overview: 'Extractivio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Conversions API, Convert API, and Usage API. Tagged areas include Finance, Data Extraction, Automation, and Banking.


  The Extractivio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Extractivio''s developer surface includes authentication, support, documentation, getting-started guide, pricing, signup flow, and 19 more developer resources.'
plans:
- name: Extractivio Plans Pricing
  plan_count: 3
  slug: extractivio-com-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: Extractivio Rate Limits
  slug: extractivio-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Extractivio API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: extractivio-com-rules
score:
  band: developing
  composite: 50.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 20.4
      score: 24.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.04
  coverage:
    artifact_dirs: 20
    catalog_earned: 74.2
    catalog_earned_first_party: 20.0
    catalog_gap: 40.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 63.5
    developer_ergonomics: 39.0
    discoverability: 64.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Extractivio Authentication
  slug: extractivio-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Extractivio Domain Security
  slug: extractivio-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: extractivio-com-convert-and-review
  slug: extractivio-com-convert-and-review
  url: https://artifacts.apis.io/extractivio-com/skills/extractivio-com-convert-and-review.md
slug: extractivio-com
tags:
- Finance
- Data Extraction
- Automation
- Banking
website: https://www.extractivio.com/en
---
