---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 46
  human_in_the_loop: 3
  name: Zügle Agentic Access
  operation_count: 84
  slug: zuegle-com-agentic-access
  summary_line: 84 operations · 46 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://zuegle.com
  baseurl_source: declared
  description: Admin-only ad management and event-log inspection. Requires role "admin".
  name: Zügle Admin API
  slug: zuegle-com-admin-api
- baseURL: https://zuegle.com
  baseurl_source: declared
  description: First-party ("house") ad slot — impression selection and click-through.
  name: Zügle Ads API
  slug: zuegle-com-ads-api
- baseURL: https://zuegle.com
  baseurl_source: declared
  description: PIN login, session lifecycle, and data-subject rights (GDPR export/erasure).
  name: Zügle Auth API
  slug: zuegle-com-auth-api
- baseURL: https://zuegle.com
  baseurl_source: declared
  description: The Experiences/needs board — logged-in users post, the owner moderates, only approved posts are public.
  name: Zügle Experiences API
  slug: zuegle-com-experiences-api
- baseURL: https://zuegle.com
  baseurl_source: declared
  description: Ingest, list, re-evaluate and delete apartment-comparison records.
  name: Zügle Listings API
  slug: zuegle-com-listings-api
- baseURL: https://zuegle.com
  baseurl_source: declared
  description: Static municipality reference data and favorable-municipality ranking.
  name: Zügle Municipalities API
  slug: zuegle-com-municipalities-api
- baseURL: https://zuegle.com
  baseurl_source: declared
  description: The org API from Zügle — 17 operation(s) for org.
  name: Zügle Org API
  slug: zuegle-com-org-api
- baseURL: https://zuegle.com
  baseurl_source: declared
  description: Export or erase everything Zügle stores about the caller's own profile.
  name: Zügle Privacy API
  slug: zuegle-com-privacy-api
- baseURL: https://zuegle.com
  baseurl_source: declared
  description: Health/build info and the rotating background photo.
  name: Zügle System API
  slug: zuegle-com-system-api
- baseURL: https://zuegle.com
  baseurl_source: declared
  description: Swiss income-tax lookups and municipality tax detail, backed by the undocumented ESTV calculator.
  name: Zügle Tax API
  slug: zuegle-com-tax-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/zuegle-com/capabilities/zuegle-com-capability-edges.yml
  title: Zügle Business Capability Map
  type: CapabilityMap
  url: capabilities/zuegle-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/zuegle-com/agentic-access/zuegle-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zuegle-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/zuegle-com/rules/zuegle-com-rules.yml
  title: ''
  type: Spectral
  url: rules/zuegle-com-rules.yml
- group: design
  href: https://artifacts.apis.io/zuegle-com/json-ld/zuegle-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zuegle-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/zuegle-com/vocabulary/zuegle-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zuegle-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zuegle-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zuegle-com/data-model/zuegle-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zuegle-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/zuegle-com/conventions/zuegle-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/zuegle-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/zuegle-com/conventions/zuegle-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zuegle-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://zuegle.com/terms
- group: design
  href: https://artifacts.apis.io/zuegle-com/errors/zuegle-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zuegle-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zuegle-com/conformance/zuegle-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zuegle-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zuegle-com/llms/zuegle-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zuegle-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/zuegle-com/well-known/zuegle-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zuegle-com-security.txt
- group: agent
  href: https://artifacts.apis.io/zuegle-com/well-known/zuegle-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zuegle-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/zuegle-com/hosts/zuegle-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zuegle-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/zuegle-com/vendors/zuegle-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zuegle-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/zuegle-com/authentication/zuegle-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zuegle-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zuegle-com/security/zuegle-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zuegle-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zuegle-com/security/zuegle-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zuegle-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zuegle.com/
- group: docs
  title: ''
  type: Documentation
  url: https://zuegle.com/en/guides/
- group: docs
  title: ''
  type: APIReference
  url: https://zuegle.com/api-docs.html
- group: company
  title: ''
  type: About
  url: https://zuegle.com/en/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zuegle.com/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zuegle.com/en/terms
created: '2026-11-29'
description: Zügle is a Swiss-based service that helps users evaluate the financial impact of moving residences. By comparing rent, income tax, and commute costs between the current home and a potential new apartment, Zügle provides a single monthly figure indicating whether moving would save or cost money. The platform integrates data from the Federal Tax Administration and public transport pricing to deliver comprehensive cost analyses, allowing users to make informed relocation decisions.
image: https://zuegle.com/icon-512-maskable.png
json_schemas:
- name: CommuteCostEstimate
  property_count: 17
  slug: zuegle-com-commute-cost-estimate
- name: IngestRequest
  property_count: 8
  slug: zuegle-com-ingest-request
- name: ListingRecommendations
  property_count: 10
  slug: zuegle-com-listing-recommendations
- name: ListingRecord
  property_count: 18
  slug: zuegle-com-listing-record
- name: Profile
  property_count: 18
  slug: zuegle-com-profile
- name: RentBenchmark
  property_count: 6
  slug: zuegle-com-rent-benchmark
jsonld:
- class_count: 71
  name: Zuegle Com Context
  property_count: 301
  slug: zuegle-com-context
layout: provider
modified: '2026-11-29'
name: Zügle
nav: Providers
network: true
overview: 'Zügle publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Admin API, Ads API, Auth API, and 7 more. Tagged areas include Company, Real Estate, Finance, Relocation, and Swiss.


  The Zügle catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zügle''s developer surface includes authentication, documentation, API reference, and 23 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Zügle API Rules
  rule_count: 62
  severity_counts:
    error: 46
    hint: 0
    info: 4
    warn: 12
  slug: zuegle-com-rules
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 40.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.05
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 75.8
    developer_ergonomics: 29.7
    discoverability: 83.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
security:
- kind: authentication
  name: Zügle Authentication
  slug: zuegle-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Zügle Domain Security
  slug: zuegle-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zügle Vulnerability Disclosure
  slug: zuegle-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: zuegle-com-admin-review-experience
  slug: zuegle-com-admin-review-experience
  url: https://artifacts.apis.io/zuegle-com/skills/zuegle-com-admin-review-experience.md
- name: zuegle-com-auth-signup-login-getme
  slug: zuegle-com-auth-signup-login-getme
  url: https://artifacts.apis.io/zuegle-com/skills/zuegle-com-auth-signup-login-getme.md
- name: zuegle-com-ingest-and-review-listings
  slug: zuegle-com-ingest-and-review-listings
  url: https://artifacts.apis.io/zuegle-com/skills/zuegle-com-ingest-and-review-listings.md
- name: zuegle-com-manage-experiences
  slug: zuegle-com-manage-experiences
  url: https://artifacts.apis.io/zuegle-com/skills/zuegle-com-manage-experiences.md
slug: zuegle-com
tags:
- Company
- Real Estate
- Finance
- Relocation
- Swiss
website: https://zuegle.com/
---
