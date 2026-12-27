---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SparkLaunch Agentic Access
  operation_count: 20
  slug: sparklaun-ch-agentic-access
  summary_line: 20 operations
api_count: 1
apis:
- baseURL: https://sparklaun.ch
  baseurl_source: declared
  description: The Compare API from SparkLaunch — 2 operation(s) for compare.
  name: SparkLaunch Compare API
  slug: sparklaun-ch-compare-api
- baseURL: https://sparklaun.ch
  baseurl_source: declared
  description: The Facts.json API from SparkLaunch — 1 operation(s) for facts.json.
  name: SparkLaunch Facts.json API
  slug: sparklaun-ch-facts-json-api
- baseURL: https://sparklaun.ch
  baseurl_source: declared
  description: The Features API from SparkLaunch — 1 operation(s) for features.
  name: SparkLaunch Features API
  slug: sparklaun-ch-features-api
- baseURL: https://sparklaun.ch
  baseurl_source: declared
  description: The Pricing API from SparkLaunch — 1 operation(s) for pricing.
  name: SparkLaunch Pricing API
  slug: sparklaun-ch-pricing-api
- baseURL: https://sparklaun.ch
  baseurl_source: declared
  description: The Public API from SparkLaunch — 5 operation(s) for public.
  name: SparkLaunch Public API
  slug: sparklaun-ch-public-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/sparklaun-ch/agentic-access/sparklaun-ch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sparklaun-ch-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sparklaun-ch/plans/sparklaun-ch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sparklaun-ch-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sparklaun-ch/rules/sparklaun-ch-rules.yml
  title: ''
  type: Spectral
  url: rules/sparklaun-ch-rules.yml
- group: design
  href: https://artifacts.apis.io/sparklaun-ch/json-ld/sparklaun-ch-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sparklaun-ch-context.jsonld
- group: design
  href: https://artifacts.apis.io/sparklaun-ch/vocabulary/sparklaun-ch-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sparklaun-ch-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sparklaun-ch/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sparklaun-ch/data-model/sparklaun-ch-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sparklaun-ch-data-model.yml
- group: design
  href: https://artifacts.apis.io/sparklaun-ch/errors/sparklaun-ch-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sparklaun-ch-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sparklaun-ch/conformance/sparklaun-ch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sparklaun-ch-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sparklaun-ch/llms/sparklaun-ch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sparklaun-ch-llms.txt
- group: agent
  href: https://artifacts.apis.io/sparklaun-ch/well-known/sparklaun-ch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sparklaun-ch-well-known.yml
- group: other
  href: https://artifacts.apis.io/sparklaun-ch/hosts/sparklaun-ch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sparklaun-ch-hosts.yml
- group: other
  href: https://artifacts.apis.io/sparklaun-ch/vendors/sparklaun-ch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sparklaun-ch-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://sparklaun.ch/llms.txt
- group: auth
  href: https://artifacts.apis.io/sparklaun-ch/security/sparklaun-ch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sparklaun-ch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sparklaun.ch/
- group: docs
  title: ''
  type: Documentation
  url: https://sparklaun.ch/help
- group: commercial
  title: ''
  type: Pricing
  url: https://sparklaun.ch/pricing
- group: company
  title: ''
  type: Blog
  url: https://sparklaun.ch/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sparklaun.ch/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sparklaun.ch/terms-and-conditions
created: '2026-11-25'
description: SparkLaunch provides an operating system for fundable startups, offering tools to incorporate a company, manage equity, track investor relations, and automate compliance. The platform combines AI-driven workflows with a unified dashboard, enabling founders to launch, grow, and maintain their businesses efficiently. It includes features such as cap table management, safe ownership calculators, and integration with popular services, aiming to democratize entrepreneurship for founders worldwide.
image: https://sparklaun.ch/brand/sparklaunch-og.png
json_schemas:
- name: GuideSummary
  property_count: 18
  slug: sparklaun-ch-guide-summary
- name: PublicApiIndexResponse
  property_count: 4
  slug: sparklaun-ch-public-api-index-response
- name: PublicDiscoveryItem
  property_count: 7
  slug: sparklaun-ch-public-discovery-item
- name: PublicFactsEnvelope
  property_count: 10
  slug: sparklaun-ch-public-facts-envelope
jsonld:
- class_count: 6
  name: Sparklaun Ch Context
  property_count: 41
  slug: sparklaun-ch-context
layout: provider
modified: '2026-11-25'
name: SparkLaunch
nav: Providers
network: true
overview: 'SparkLaunch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Compare API, Facts.json API, Features API, and 2 more. Tagged areas include Startups, Incorporation, Equity Management, Artificial Intelligence, and Fundraising.


  The SparkLaunch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SparkLaunch''s developer surface includes API reference, documentation, pricing, engineering blog, and 17 more developer resources.'
plans:
- name: SparkLaunch Plans Pricing
  plan_count: 7
  slug: sparklaun-ch-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: SparkLaunch API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: sparklaun-ch-rules
score:
  band: developing
  composite: 40.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 40.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.7
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 59.5
    developer_ergonomics: 24.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: SparkLaunch Domain Security
  slug: sparklaun-ch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sparklaun-ch
tags:
- Startups
- Incorporation
- Equity Management
- Artificial Intelligence
- Fundraising
website: https://sparklaun.ch/
---
