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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 170
  human_in_the_loop: 20
  name: Opioid Treatment Directory Agentic Access
  operation_count: 275
  slug: opioidtreatment-fyi-agentic-access
  summary_line: 275 operations · 170 acting · 20 human-in-the-loop
api_count: 2
apis:
- baseURL: https://opioidtreatment.fyi/api/v1
  baseurl_source: declared
  description: The Academy API from Opioid Treatment Directory — 2 operation(s) for academy.
  name: Opioid Treatment Directory Academy API
  slug: opioidtreatment-fyi-academy-api
- baseURL: https://opioidtreatment.fyi/api/v1
  baseurl_source: declared
  description: The Admin API from Opioid Treatment Directory — 166 operation(s) for admin.
  name: Opioid Treatment Directory Admin API
  slug: opioidtreatment-fyi-admin-api
- baseURL: https://opioidtreatment.fyi/api/v1
  baseurl_source: declared
  description: The Categories API from Opioid Treatment Directory — 1 operation(s) for categories.
  name: Opioid Treatment Directory Categories API
  slug: opioidtreatment-fyi-categories-api
- baseURL: https://opioidtreatment.fyi/api/v1
  baseurl_source: declared
  description: The Certificates API from Opioid Treatment Directory — 1 operation(s) for certificates.
  name: Opioid Treatment Directory Certificates API
  slug: opioidtreatment-fyi-certificates-api
- baseURL: https://opioidtreatment.fyi/api/v1
  baseurl_source: declared
  description: The Listings API from Opioid Treatment Directory — 2 operation(s) for listings.
  name: Opioid Treatment Directory Listings API
  slug: opioidtreatment-fyi-listings-api
- baseURL: https://opioidtreatment.fyi/api/v1
  baseurl_source: declared
  description: The Places API from Opioid Treatment Directory — 1 operation(s) for places.
  name: Opioid Treatment Directory Places API
  slug: opioidtreatment-fyi-places-api
- baseURL: https://opioidtreatment.fyi/api/v1
  baseurl_source: declared
  description: The Product Categories API from Opioid Treatment Directory — 1 operation(s) for product categories.
  name: Opioid Treatment Directory Product Categories API
  slug: opioidtreatment-fyi-product-categories-api
- baseURL: https://opioidtreatment.fyi/api/v1
  baseurl_source: declared
  description: The Products API from Opioid Treatment Directory — 2 operation(s) for products.
  name: Opioid Treatment Directory Products API
  slug: opioidtreatment-fyi-products-api
- baseURL: https://opioidtreatment.fyi/api/v1
  baseurl_source: declared
  description: The Sources API from Opioid Treatment Directory — 1 operation(s) for sources.
  name: Opioid Treatment Directory Sources API
  slug: opioidtreatment-fyi-sources-api
- baseURL: https://opioidtreatment.fyi/api/v1
  baseurl_source: declared
  description: The Sponsor API from Opioid Treatment Directory — 2 operation(s) for sponsor.
  name: Opioid Treatment Directory Sponsor API
  slug: opioidtreatment-fyi-sponsor-api
- baseURL: https://opioidtreatment.fyi/api/v1
  baseurl_source: declared
  description: The Stats API from Opioid Treatment Directory — 1 operation(s) for stats.
  name: Opioid Treatment Directory Stats API
  slug: opioidtreatment-fyi-stats-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/opioidtreatment-fyi/capabilities/opioidtreatment-fyi-capability-edges.yml
  title: Opioid Treatment Directory Business Capability Map
  type: CapabilityMap
  url: capabilities/opioidtreatment-fyi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/opioidtreatment-fyi/agentic-access/opioidtreatment-fyi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opioidtreatment-fyi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/opioidtreatment-fyi/rules/opioidtreatment-fyi-rules.yml
  title: ''
  type: Spectral
  url: rules/opioidtreatment-fyi-rules.yml
- group: design
  href: https://artifacts.apis.io/opioidtreatment-fyi/json-ld/opioidtreatment-fyi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/opioidtreatment-fyi-context.jsonld
- group: design
  href: https://artifacts.apis.io/opioidtreatment-fyi/vocabulary/opioidtreatment-fyi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/opioidtreatment-fyi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/opioidtreatment-fyi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/opioidtreatment-fyi/data-model/opioidtreatment-fyi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opioidtreatment-fyi-data-model.yml
- group: auth
  href: https://artifacts.apis.io/opioidtreatment-fyi/security/opioidtreatment-fyi-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/opioidtreatment-fyi-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/opioidtreatment-fyi/errors/opioidtreatment-fyi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opioidtreatment-fyi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opioidtreatment-fyi/conformance/opioidtreatment-fyi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opioidtreatment-fyi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/opioidtreatment-fyi/llms/opioidtreatment-fyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opioidtreatment-fyi-llms.txt
- group: other
  href: https://artifacts.apis.io/opioidtreatment-fyi/a2a/opioidtreatment-fyi-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/opioidtreatment-fyi-a2a.yml
- group: auth
  href: https://artifacts.apis.io/opioidtreatment-fyi/well-known/opioidtreatment-fyi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/opioidtreatment-fyi-security.txt
- group: agent
  href: https://artifacts.apis.io/opioidtreatment-fyi/well-known/opioidtreatment-fyi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opioidtreatment-fyi-well-known.yml
- group: other
  href: https://artifacts.apis.io/opioidtreatment-fyi/hosts/opioidtreatment-fyi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opioidtreatment-fyi-hosts.yml
- group: other
  href: https://artifacts.apis.io/opioidtreatment-fyi/vendors/opioidtreatment-fyi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/opioidtreatment-fyi-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://opioidtreatment.fyi/news
- group: auth
  href: https://artifacts.apis.io/opioidtreatment-fyi/security/opioidtreatment-fyi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/opioidtreatment-fyi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/opioidtreatment-fyi/security/opioidtreatment-fyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opioidtreatment-fyi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opioidtreatment.fyi
- group: docs
  title: ''
  type: Documentation
  url: https://opioidtreatment.fyi/developers
- group: docs
  title: ''
  type: APIReference
  url: https://opioidtreatment.fyi/api/v1/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opioidtreatment.fyi/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opioidtreatment.fyi/privacy
- group: operate
  title: ''
  type: Support
  url: https://opioidtreatment.fyi/support
- group: operate
  title: ''
  type: Contact
  url: https://opioidtreatment.fyi/contact
created: '2026-11-16'
description: Opioid Treatment Directory provides a searchable directory of opioid treatment providers across the United States and other countries. Users can find providers, compare medications, care settings, and contact details, and access treatment guides, tools, and resources. The platform aims to help individuals locate appropriate treatment options and connect with qualified clinicians.
image: https://opioidtreatment.fyi/og
jsonld:
- class_count: 14
  name: Opioidtreatment Fyi Context
  property_count: 85
  slug: opioidtreatment-fyi-context
layout: provider
modified: '2026-11-16'
name: Opioid Treatment Directory
nav: Providers
network: true
overview: 'Opioid Treatment Directory publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Academy API, Admin API, Categories API, and 8 more. Tagged areas include Company, Health, Directory, and Opioid Treatment.


  The Opioid Treatment Directory catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Opioid Treatment Directory''s developer surface includes documentation, API reference, support, and 23 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Opioid Treatment Directory API Rules
  rule_count: 45
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 11
  slug: opioidtreatment-fyi-rules
score:
  band: developing
  composite: 40.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 12.1
      score: 23.1
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 33.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.87
  coverage:
    artifact_dirs: 21
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 57.3
    developer_ergonomics: 22.7
    discoverability: 76.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
security:
- kind: domain-security
  name: Opioid Treatment Directory Domain Security
  slug: opioidtreatment-fyi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Opioid Treatment Directory Vulnerability Disclosure
  slug: opioidtreatment-fyi-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: opioidtreatment-fyi-fetch-listings
  slug: opioidtreatment-fyi-fetch-listings
  url: https://artifacts.apis.io/opioidtreatment-fyi/skills/opioidtreatment-fyi-fetch-listings.md
slug: opioidtreatment-fyi
tags:
- Company
- Health
- Directory
- Opioid Treatment
website: https://opioidtreatment.fyi
---
