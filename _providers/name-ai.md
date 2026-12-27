---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 70.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Name.ai Agentic Access
  operation_count: 11
  slug: name-ai-agentic-access
  summary_line: 11 operations · 4 acting
api_count: 1
apis:
- baseURL: https://name.ai
  baseurl_source: declared
  description: The Batch API from Name.ai — 1 operation(s) for batch.
  name: Name.ai Batch API
  slug: name-ai-batch-api
- baseURL: https://name.ai
  baseurl_source: declared
  description: The Domain API from Name.ai — 1 operation(s) for domain.
  name: Name.ai Domain API
  slug: name-ai-domain-api
- baseURL: https://name.ai
  baseurl_source: declared
  description: The Domains API from Name.ai — 2 operation(s) for domains.
  name: Name.ai Domains API
  slug: name-ai-domains-api
- baseURL: https://name.ai
  baseurl_source: declared
  description: The Market API from Name.ai — 1 operation(s) for market.
  name: Name.ai Market API
  slug: name-ai-market-api
- baseURL: https://name.ai
  baseurl_source: declared
  description: The Pricing API from Name.ai — 1 operation(s) for pricing.
  name: Name.ai Pricing API
  slug: name-ai-pricing-api
- baseURL: https://name.ai
  baseurl_source: declared
  description: The Tlds API from Name.ai — 1 operation(s) for tlds.
  name: Name.ai Tlds API
  slug: name-ai-tlds-api
- baseURL: https://name.ai
  baseurl_source: declared
  description: The Tools API from Name.ai — 3 operation(s) for tools.
  name: Name.ai Tools API
  slug: name-ai-tools-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/name-ai/agentic-access/name-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/name-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/name-ai/plans/name-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/name-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/name-ai/rules/name-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/name-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/name-ai/json-ld/name-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/name-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/name-ai/vocabulary/name-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/name-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/name-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/name-ai/data-model/name-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/name-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/name-ai/conventions/name-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/name-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/name-ai/conventions/name-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/name-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/name-ai/sandbox/name-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/name-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/name-ai/authentication/name-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/name-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/name-ai/errors/name-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/name-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/name-ai/conformance/name-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/name-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/name-ai/llms/name-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/name-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/name-ai/a2a/name-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/name-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/name-ai/well-known/name-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/name-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/name-ai/hosts/name-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/name-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/name-ai/vendors/name-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/name-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/name-ai/packages/name-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/name-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/name-ai/packages/name-ai-packages.yml
  title: ''
  type: Packages
  url: packages/name-ai-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://name.ai/syndicate-partners/webhooks
- group: start
  title: ''
  type: Sandbox
  url: https://name.ai/sandbox
- group: start
  title: ''
  type: Login
  url: https://app.name.ai/login
- group: other
  title: ''
  type: Leadership
  url: https://name.ai/enterprise/management
- group: auth
  href: https://artifacts.apis.io/name-ai/scopes/name-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/name-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/name-ai/security/name-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/name-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://name.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://name.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://name.ai/developers/api
- group: docs
  title: ''
  type: APIReference
  url: https://name.ai/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://name.ai/start
- group: operate
  title: ''
  type: Support
  url: https://name.ai/help-center/assistant
- group: commercial
  title: ''
  type: Pricing
  url: https://name.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://name.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://name.ai/legal/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/namekart
created: '2026-11-19'
description: Name.ai is an AI‑powered domain discovery and marketplace platform that helps founders, investors, and businesses find, acquire, and manage premium digital brands. It offers AI‑driven search, valuation, escrow‑backed transactions, broker services, brand protection, and enterprise domain management tools, covering the full domain lifecycle from discovery to resale.
image: https://name.ai/nameai.png
json_schemas:
- name: BatchOperation
  property_count: 3
  slug: name-ai-batch-operation
- name: BatchResult
  property_count: 4
  slug: name-ai-batch-result
- name: MarketListing
  property_count: 7
  slug: name-ai-market-listing
- name: Page
  property_count: 5
  slug: name-ai-page
jsonld:
- class_count: 6
  name: Name Ai Context
  property_count: 17
  slug: name-ai-context
layout: provider
modified: '2026-11-19'
name: Name.ai
nav: Providers
network: true
overview: 'Name.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Batch API, Domain API, Domains API, and 4 more. Tagged areas include Company, Artificial Intelligence, Domain, Marketplace, and Software-as-a-Service.


  The Name.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Name.ai''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, support, pricing, and 29 more developer resources.'
plans:
- name: Name.ai Plans Pricing
  plan_count: 4
  slug: name-ai-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Name.ai API Rules
  rule_count: 56
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 3
  slug: name-ai-rules
scopes:
- name: Name.ai Scopes
  scope_count: 1
  slug: name-ai-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 56.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.83
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 67.2
    developer_ergonomics: 69.2
    discoverability: 85.7
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Name.ai Authentication
  slug: name-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Name.ai Domain Security
  slug: name-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: name-ai-check-domain-prepurchase
  slug: name-ai-check-domain-prepurchase
  url: https://artifacts.apis.io/name-ai/skills/name-ai-check-domain-prepurchase.md
slug: name-ai
tags:
- Company
- Artificial Intelligence
- Domain
- Marketplace
- Software-as-a-Service
website: https://name.ai/
---
