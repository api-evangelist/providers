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
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: optimnow-io Agentic Access
  operation_count: 2
  slug: optimnow-io-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://optimtoken.optimnow.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Llm Models API from optimnow-io — 1 operation(s) for llm models.
  name: optimnow-io Llm Models API
  slug: optimnow-io-llm-models-api
- baseURL: https://optimtoken.optimnow.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Pricing API from optimnow-io — 1 operation(s) for pricing.
  name: optimnow-io Pricing API
  slug: optimnow-io-pricing-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/optimnow-io/mcp/optimnow-io-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/optimnow-io-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/optimnow-io/agentic-access/optimnow-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/optimnow-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/optimnow-io/rules/optimnow-io-rules.yml
  title: ''
  type: Spectral
  url: rules/optimnow-io-rules.yml
- group: design
  href: https://artifacts.apis.io/optimnow-io/json-ld/optimnow-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/optimnow-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/optimnow-io/vocabulary/optimnow-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/optimnow-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/optimnow-io/data-model/optimnow-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/optimnow-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/optimnow-io/conformance/optimnow-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/optimnow-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/optimnow-io/llms/optimnow-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/optimnow-io-llms.txt
- group: other
  href: https://artifacts.apis.io/optimnow-io/hosts/optimnow-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/optimnow-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/optimnow-io/vendors/optimnow-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/optimnow-io-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.optimnow.io/news
- group: auth
  href: https://artifacts.apis.io/optimnow-io/security/optimnow-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/optimnow-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://optimnow.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.optimnow.io/guide
- group: docs
  title: ''
  type: Documentation
  url: https://www.optimnow.io/guide
- group: docs
  title: ''
  type: APIReference
  url: https://optimtoken.optimnow.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.optimnow.io/guide
- group: operate
  title: ''
  type: Support
  url: https://www.optimnow.io/contact
- group: company
  title: ''
  type: Blog
  url: https://www.optimnow.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OptimNow
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.optimnow.io/termsofuse
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.optimnow.io/privacypolicy
- group: commercial
  href: https://artifacts.apis.io/optimnow-io/terms/optimnow-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/optimnow-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/optimnow-io/privacy/optimnow-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/optimnow-io-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/optimnow-io/data-license/optimnow-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/optimnow-io-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/optimnow/cloud-finops-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/optimnow/ir-france-skill
created: '2026-10-30'
description: OptimNow provides smart cloud financial operations (FinOps) services, leveraging AI-driven insights to help businesses optimize cloud spend, improve sustainability, and accelerate cost savings. Their offerings include cloud assessment, rapid optimization, governance, and ongoing enablement, targeting enterprises seeking measurable cloud cost reductions and sustainable operations.
image: https://static.wixstatic.com/media/891cf4_2661b26bd0c846139586dd6eeab8b146%7Emv2.jpg/v1/fit/w_2500,h_1330,al_c/891cf4_2661b26bd0c846139586dd6eeab8b146%7Emv2.jpg
json_schemas:
- name: ComputeInstance
  property_count: 0
  slug: optimnow-io-compute-instance
- name: LLMMeta
  property_count: 0
  slug: optimnow-io-llmmeta
- name: LLMModel
  property_count: 11
  slug: optimnow-io-llmmodel
- name: PricingMeta
  property_count: 0
  slug: optimnow-io-pricing-meta
jsonld:
- class_count: 1
  name: Optimnow Io Context
  property_count: 11
  slug: optimnow-io-context
layout: provider
modified: '2026-10-30'
name: optimnow-io
nav: Providers
network: true
overview: 'optimnow-io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Llm Models API and Pricing API. Tagged areas include Company, FinOps, Cloud Optimization, Artificial Intelligence, and Sustainability.


  The optimnow-io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  optimnow-io''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 22 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: optimnow-io API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: optimnow-io-rules
score:
  band: developing
  composite: 47.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 47.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.19
  coverage:
    artifact_dirs: 23
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 40.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 56.5
    contract_governance: 22.0
    contract_quality: 63.3
    developer_ergonomics: 47.0
    discoverability: 76.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/optimnow-io/optimnow-io-2026-11-03T140716.png
security:
- kind: domain-security
  name: optimnow-io Domain Security
  slug: optimnow-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: optimnow-io
tags:
- Company
- FinOps
- Cloud Optimization
- Artificial Intelligence
- Sustainability
website: https://optimnow.io/
---
