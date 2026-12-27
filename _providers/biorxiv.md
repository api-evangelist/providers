---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: bioRxiv Agentic Access
  operation_count: 9
  slug: biorxiv-agentic-access
  summary_line: 9 operations
api_count: 2
apis:
- baseURL: https://api.biorxiv.org
  baseurl_source: declared
  description: The Details API from bioRxiv — 2 operation(s) for details.
  name: bioRxiv Details API
  slug: biorxiv-details-api
- baseURL: https://api.biorxiv.org
  baseurl_source: declared
  description: The Funder API from bioRxiv — 1 operation(s) for funder.
  name: bioRxiv Funder API
  slug: biorxiv-funder-api
- baseURL: https://api.biorxiv.org
  baseurl_source: declared
  description: The Pub API from bioRxiv — 1 operation(s) for pub.
  name: bioRxiv Pub API
  slug: biorxiv-pub-api
- baseURL: https://api.biorxiv.org
  baseurl_source: declared
  description: The Publisher API from bioRxiv — 1 operation(s) for publisher.
  name: bioRxiv Publisher API
  slug: biorxiv-publisher-api
- baseURL: https://api.biorxiv.org
  baseurl_source: declared
  description: The Pubs API from bioRxiv — 2 operation(s) for pubs.
  name: bioRxiv Pubs API
  slug: biorxiv-pubs-api
- baseURL: https://api.biorxiv.org
  baseurl_source: declared
  description: The Sum API from bioRxiv — 1 operation(s) for sum.
  name: bioRxiv Sum API
  slug: biorxiv-sum-api
- baseURL: https://api.biorxiv.org
  baseurl_source: declared
  description: The Usage API from bioRxiv — 1 operation(s) for usage.
  name: bioRxiv Usage API
  slug: biorxiv-usage-api
artifact_total: 28
collections:
- collection_type: open
  name: bioRxiv REST Details API
  slug: open-biorxiv-details-api
- collection_type: open
  name: bioRxiv REST Details Funder API
  slug: open-biorxiv-funder-api
- collection_type: open
  name: bioRxiv REST Details Pub API
  slug: open-biorxiv-pub-api
- collection_type: open
  name: bioRxiv REST Details Publisher API
  slug: open-biorxiv-publisher-api
- collection_type: open
  name: bioRxiv REST Details Pubs API
  slug: open-biorxiv-pubs-api
- collection_type: open
  name: bioRxiv REST Details Sum API
  slug: open-biorxiv-sum-api
- collection_type: open
  name: bioRxiv REST Details Usage API
  slug: open-biorxiv-usage-api
common:
- group: other
  href: https://artifacts.apis.io/biorxiv/capabilities/biorxiv-capability-edges.yml
  title: bioRxiv Business Capability Map
  type: CapabilityMap
  url: capabilities/biorxiv-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/biorxiv/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/biorxiv/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/biorxiv/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: agent
  href: https://artifacts.apis.io/biorxiv/agentic-access/biorxiv-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/biorxiv-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/biorxiv/security/biorxiv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/biorxiv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.biorxiv.org/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.biorxiv.org/content/about-biorxiv
- group: company
  title: ''
  type: About
  url: https://www.biorxiv.org/about-biorxiv
- group: commercial
  href: https://artifacts.apis.io/biorxiv/terms/biorxiv-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/biorxiv-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/biorxiv/eligibility/biorxiv-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/biorxiv-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/biorxiv/ai-preferences/biorxiv-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/biorxiv-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/biorxiv/data-license/biorxiv-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/biorxiv-data-license.yml
created: '2026-06-13'
description: Cold Spring Harbor Laboratory preprint server for biology providing a REST API for searching and accessing preprint metadata, full text, and category-filtered biological research. The API enables programmatic access to preprint and published article metadata from bioRxiv and medRxiv repositories.
examples:
- key_count: 2
  name: Content Details Response
  slug: content-details-response
- key_count: 2
  name: Content Summary Statistics Response
  slug: content-summary-statistics-response
- key_count: 2
  name: Published Preprint Response
  slug: published-preprint-response
- key_count: 2
  name: Usage Statistics Response
  slug: usage-statistics-response
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/biorxiv.png
json_schemas:
- name: PreprintMetadata
  property_count: 14
  slug: preprint-metadata
- name: PublishedPreprintMetadata
  property_count: 12
  slug: published-preprint
- name: StatisticsSchemas
  property_count: 0
  slug: statistics
jsonld:
- class_count: 24
  name: context Context
  property_count: 26
  slug: context
layout: provider
modified: '2026-06-13'
name: bioRxiv
nav: Providers
network: true
overview: 'bioRxiv publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Details API, Funder API, Pub API, and 4 more. Tagged areas include Biology, Preprints, Research, Open Access, and Life Sciences.


  The bioRxiv catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 11
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: bioRxiv — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: biorxiv-jsonschema-spectral-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 12.1
      score: 7.6
      weight: 0.15
    base: 29.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.38
  coverage:
    artifact_dirs: 21
    catalog_earned: 53.3
    catalog_earned_first_party: 0.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 9.8
    contract_quality: 58.9
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 28.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/biorxiv/biorxiv-2026-06-20T173251.png
security:
- kind: domain-security
  name: bioRxiv Domain Security
  slug: biorxiv-domain-security
  summary_line: TLSv1.3
slug: biorxiv
tags:
- Biology
- Preprints
- Research
- Open Access
- Life Sciences
- Scientific Publications
- Research Repository
website: https://www.biorxiv.org/
---
