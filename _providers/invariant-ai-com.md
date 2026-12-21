---
access_model:
  confidence: medium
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
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.0
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 32
  human_in_the_loop: 2
  name: Invariant AI Agentic Access
  operation_count: 68
  slug: invariant-ai-com-agentic-access
  summary_line: 68 operations · 32 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.invariant-ai.com
  baseurl_source: declared
  description: The catalog API from Invariant AI, for catalog.
  name: Invariant AI Catalog API
  slug: invariant-ai-com-catalog-api
- baseURL: https://api.invariant-ai.com
  baseurl_source: declared
  description: The enrich API from Invariant AI, for enrich.
  name: Invariant AI Enrich API
  slug: invariant-ai-com-enrich-api
- baseURL: https://api.invariant-ai.com
  baseurl_source: declared
  description: The fetch API from Invariant AI, for fetch.
  name: Invariant AI Fetch API
  slug: invariant-ai-com-fetch-api
- baseURL: https://api.invariant-ai.com
  baseurl_source: declared
  description: The field-requests API from Invariant AI, for field-requests.
  name: Invariant AI Field Requests API
  slug: invariant-ai-com-field-requests-api
- baseURL: https://api.invariant-ai.com
  baseurl_source: declared
  description: The geocode API from Invariant AI, for geocode.
  name: Invariant AI Geocode API
  slug: invariant-ai-com-geocode-api
- baseURL: https://api.invariant-ai.com
  baseurl_source: declared
  description: The health API from Invariant AI, for health.
  name: Invariant AI Health API
  slug: invariant-ai-com-health-api
- baseURL: https://api.invariant-ai.com
  baseurl_source: declared
  description: The keys API from Invariant AI, for keys.
  name: Invariant AI Keys API
  slug: invariant-ai-com-keys-api
- baseURL: https://api.invariant-ai.com
  baseurl_source: declared
  description: The marine API from Invariant AI, for marine.
  name: Invariant AI Marine API
  slug: invariant-ai-com-marine-api
- baseURL: https://api.invariant-ai.com
  baseurl_source: declared
  description: The mcp API from Invariant AI, for mcp.
  name: Invariant AI MCP API
  slug: invariant-ai-com-mcp-api
- baseURL: https://api.invariant-ai.com
  baseurl_source: declared
  description: The permits API from Invariant AI, for permits.
  name: Invariant AI Permits API
  slug: invariant-ai-com-permits-api
- baseURL: https://api.invariant-ai.com
  baseurl_source: declared
  description: The proximity API from Invariant AI, for proximity.
  name: Invariant AI Proximity API
  slug: invariant-ai-com-proximity-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/invariant-ai-com/agentic-access/invariant-ai-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/invariant-ai-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/invariant-ai-com/plans/invariant-ai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/invariant-ai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/invariant-ai-com/rules/invariant-ai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/invariant-ai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/invariant-ai-com/json-ld/invariant-ai-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/invariant-ai-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/invariant-ai-com/vocabulary/invariant-ai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/invariant-ai-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/invariant-ai-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/invariant-ai-com/data-model/invariant-ai-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/invariant-ai-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/invariant-ai-com/changelog/invariant-ai-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/invariant-ai-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/invariant-ai-com/conventions/invariant-ai-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/invariant-ai-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/invariant-ai-com/conventions/invariant-ai-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/invariant-ai-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/invariant-ai-com/authentication/invariant-ai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/invariant-ai-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/invariant-ai-com/errors/invariant-ai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/invariant-ai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/invariant-ai-com/conformance/invariant-ai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/invariant-ai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/invariant-ai-com/llms/invariant-ai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/invariant-ai-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/invariant-ai-com/well-known/invariant-ai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/invariant-ai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/invariant-ai-com/hosts/invariant-ai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/invariant-ai-com-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://invariant-ai.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://invariant-ai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://invariant-ai.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://invariant-ai.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.invariant-ai.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/in-variant
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.invariant-ai.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.invariant-ai.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://invariant-ai.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.invariant-ai.com/quickstart
- group: auth
  href: https://artifacts.apis.io/invariant-ai-com/security/invariant-ai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/invariant-ai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://invariant-ai.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.invariant-ai.com/
created: '2026-12-07'
description: Invariant Earth provides a unified API delivering U.S. address-to-parcel matching along with building, terrain, hazard, and infrastructure data. Their platform enables developers to query land, power, property, and environmental information for planning and analysis.
image: https://invariant-ai.com/og/invariant-ai-physical-world.jpg
json_schemas:
- name: FieldRequestCreate
  property_count: 15
  slug: invariant-ai-com-field-request-create
- name: NearestOp
  property_count: 9
  slug: invariant-ai-com-nearest-op
- name: PermitDetailResponse
  property_count: 32
  slug: invariant-ai-com-permit-detail-response
- name: PermitSearchRequest
  property_count: 8
  slug: invariant-ai-com-permit-search-request
- name: PermitVocabularyResponse
  property_count: 20
  slug: invariant-ai-com-permit-vocabulary-response
- name: VesselScreenResponse
  property_count: 13
  slug: invariant-ai-com-vessel-screen-response
jsonld:
- class_count: 120
  name: Invariant Ai Com Context
  property_count: 303
  slug: invariant-ai-com-context
layout: provider
modified: '2026-12-07'
name: Invariant AI
nav: Providers
network: true
overview: 'Invariant AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Catalog API, Enrich API, Fetch API, and 8 more. Tagged areas include Company, Data, Geospatial, and Infrastructure.


  The Invariant AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Invariant AI''s developer surface includes changelog, authentication, pricing, engineering blog, getting-started guide, documentation, and 23 more developer resources.'
plans:
- name: Invariant AI Plans Pricing
  plan_count: 1
  slug: invariant-ai-com-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Invariant AI API Rules
  rule_count: 47
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 3
  slug: invariant-ai-com-rules
score:
  band: developing
  composite: 49.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.49
      facet: regulatory
      mean: 15.1
      score: 25.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.17
  coverage:
    artifact_dirs: 25
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 63.0
    developer_ergonomics: 45.9
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.0
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/invariant-ai-com/invariant-ai-com-2026-12-08T221035.png
security:
- kind: authentication
  name: Invariant AI Authentication
  slug: invariant-ai-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Invariant AI Domain Security
  slug: invariant-ai-com-domain-security
  summary_line: DMARC
skill_count: 3
skills:
- name: invariant-ai-com-enrich-parcel
  slug: invariant-ai-com-enrich-parcel
- name: invariant-ai-com-field-request-workflow
  slug: invariant-ai-com-field-request-workflow
- name: invariant-ai-com-permit-search-and-retrieve
  slug: invariant-ai-com-permit-search-and-retrieve
slug: invariant-ai-com
tags:
- Company
- Data
- Geospatial
- Infrastructure
website: https://invariant-ai.com
---
