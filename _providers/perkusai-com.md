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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Perkusai Agentic Access
  operation_count: 4
  slug: perkusai-com-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://perkusai.com
  baseurl_source: declared
  description: The Ai API from Perkusai — 2 operation(s) for ai.
  name: Perkusai AI API
  slug: perkusai-com-ai-api
- baseURL: https://perkusai.com
  baseurl_source: declared
  description: The Deals API from Perkusai — 1 operation(s) for deals.
  name: Perkusai Deals API
  slug: perkusai-com-deals-api
- baseURL: https://perkusai.com
  baseurl_source: declared
  description: The Search API from Perkusai — 1 operation(s) for search.
  name: Perkusai Search API
  slug: perkusai-com-search-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/perkusai-com/agentic-access/perkusai-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/perkusai-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/perkusai-com/rules/perkusai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/perkusai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/perkusai-com/json-ld/perkusai-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/perkusai-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/perkusai-com/vocabulary/perkusai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/perkusai-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/perkusai-com/data-model/perkusai-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/perkusai-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/perkusai-com/errors/perkusai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/perkusai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/perkusai-com/conformance/perkusai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/perkusai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/perkusai-com/llms/perkusai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/perkusai-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/perkusai-com/well-known/perkusai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/perkusai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/perkusai-com/hosts/perkusai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/perkusai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/perkusai-com/vendors/perkusai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/perkusai-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://perkusai.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://perkusai.com/privacy.html
- group: auth
  href: https://artifacts.apis.io/perkusai-com/security/perkusai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perkusai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://perkusai.com/
created: '2026-11-20'
description: Perkusai offers an AI-powered shopping experience, allowing users to describe desired products in plain language. The platform leverages artificial intelligence to match user preferences with millions of items on Amazon, providing curated options within the user’s budget. It aims to simplify online purchasing by translating natural language requests into actionable product selections, enhancing convenience and personalization for shoppers.
image: https://perkusai.lt/og-image.png
json_schemas:
- name: AiSearchResult
  property_count: 13
  slug: perkusai-com-ai-search-result
- name: ServiceStatus
  property_count: 6
  slug: perkusai-com-service-status
jsonld:
- class_count: 3
  name: Perkusai Com Context
  property_count: 34
  slug: perkusai-com-context
layout: provider
modified: '2026-11-20'
name: Perkusai
nav: Providers
network: true
overview: 'Perkusai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: AI API, Deals API, and Search API. Tagged areas include Company, Artificial Intelligence, Shopping, E-Commerce, and Personalization.


  The Perkusai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Perkusai API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: perkusai-com-rules
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 34.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.84
  coverage:
    artifact_dirs: 19
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 40.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 69.4
    developer_ergonomics: 0.0
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Perkusai Domain Security
  slug: perkusai-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: perkusai-com
tags:
- Company
- Artificial Intelligence
- Shopping
- E-Commerce
- Personalization
website: https://perkusai.com/
---
