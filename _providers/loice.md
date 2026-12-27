---
access_model:
  confidence: medium
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 3
  name: Loice Agentic Access
  operation_count: 46
  slug: loice-agentic-access
  summary_line: 46 operations · 27 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.loice.ai
  baseurl_source: declared
  description: The Campaigns API from Loice, for campaigns.
  name: Loice Campaigns API
  slug: loice-campaigns-api
- baseURL: https://app.loice.ai
  baseurl_source: declared
  description: The Employee Search API from Loice, for employee search.
  name: Loice Employee Search API
  slug: loice-employee-search-api
- baseURL: https://app.loice.ai
  baseurl_source: declared
  description: The Enrich API from Loice, for enrich.
  name: Loice Enrich API
  slug: loice-enrich-api
- baseURL: https://app.loice.ai
  baseurl_source: declared
  description: The Find API from Loice, for find.
  name: Loice Find API
  slug: loice-find-api
- baseURL: https://app.loice.ai
  baseurl_source: declared
  description: The Icp API from Loice, for icp.
  name: Loice Icp API
  slug: loice-icp-api
- baseURL: https://app.loice.ai
  baseurl_source: declared
  description: The Lead Lists API from Loice, for lead lists.
  name: Loice Lead Lists API
  slug: loice-lead-lists-api
- baseURL: https://app.loice.ai
  baseurl_source: declared
  description: The Lead Search API from Loice, for lead search.
  name: Loice Lead Search API
  slug: loice-lead-search-api
- baseURL: https://app.loice.ai
  baseurl_source: declared
  description: The Linkedin Search API from Loice, for linkedin search.
  name: Loice Linkedin Search API
  slug: loice-linkedin-search-api
- baseURL: https://app.loice.ai
  baseurl_source: declared
  description: The Openapi.json API from Loice, for openapi.json.
  name: Loice Openapi.json API
  slug: loice-openapi-json-api
- baseURL: https://app.loice.ai
  baseurl_source: declared
  description: The Points API from Loice, for points.
  name: Loice Points API
  slug: loice-points-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/loice/agentic-access/loice-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/loice-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/loice/plans/loice-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/loice-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/loice/rules/loice-rules.yml
  title: ''
  type: Spectral
  url: rules/loice-rules.yml
- group: design
  href: https://artifacts.apis.io/loice/json-ld/loice-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/loice-context.jsonld
- group: design
  href: https://artifacts.apis.io/loice/vocabulary/loice-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/loice-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/loice/data-model/loice-data-model.yml
  title: ''
  type: DataModel
  url: data-model/loice-data-model.yml
- group: design
  href: https://artifacts.apis.io/loice/conventions/loice-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/loice-conventions.yml
- group: design
  href: https://artifacts.apis.io/loice/conventions/loice-conventions.yml
  title: ''
  type: Conventions
  url: conventions/loice-conventions.yml
- group: auth
  href: https://artifacts.apis.io/loice/authentication/loice-authentication.yml
  title: ''
  type: Authentication
  url: authentication/loice-authentication.yml
- group: design
  href: https://artifacts.apis.io/loice/errors/loice-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/loice-problem-types.yml
- group: design
  href: https://artifacts.apis.io/loice/conformance/loice-conformance.yml
  title: ''
  type: Conformance
  url: conformance/loice-conformance.yml
- group: agent
  href: https://artifacts.apis.io/loice/llms/loice-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loice-llms.txt
- group: other
  href: https://artifacts.apis.io/loice/a2a/loice-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/loice-a2a.yml
- group: agent
  href: https://artifacts.apis.io/loice/well-known/loice-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/loice-well-known.yml
- group: other
  href: https://artifacts.apis.io/loice/hosts/loice-hosts.yml
  title: ''
  type: Hosts
  url: hosts/loice-hosts.yml
- group: other
  href: https://artifacts.apis.io/loice/vendors/loice-vendors.yml
  title: ''
  type: Vendors
  url: vendors/loice-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://loice.ai/legal/terms-of-service/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.loice.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://loice.ai/privacy-center/
- group: commercial
  title: ''
  type: Pricing
  url: https://loice.ai/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.loice.ai/auth/login
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.loice.ai/quickstart
- group: auth
  href: https://artifacts.apis.io/loice/security/loice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loice-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://loice.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://loice.ai/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://loice.ai/api-docs
created: '2026-12-14'
description: Loice provides AI‑powered lead generation tools that research markets, identify ideal customers, and verify contact information such as emails and phone numbers in real time. Their platform offers products like an AI ICP Builder and People & Company Search, enabling users to create ready‑made lead lists from any website. Loice’s services are delivered through a web application and public API documented at https://loice.ai/api-docs, aiming to streamline prospecting workflows for sales and marketing teams.
image: https://loice.ai/opengraph-image.png?opengraph-image.3m892k9sx4rx_.png
json_schemas:
- name: ErasedRunResult
  property_count: 4
  slug: loice-erased-run-result
- name: Person
  property_count: 25
  slug: loice-person
jsonld:
- class_count: 6
  name: Loice Context
  property_count: 58
  slug: loice-context
layout: provider
modified: '2026-12-14'
name: Loice
nav: Providers
network: true
overview: 'Loice publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Campaigns API, Employee Search API, Enrich API, and 7 more. Tagged areas include Artificial Intelligence, Lead Generation, Marketing, Sales Automation, and Data Enrichment.


  The Loice catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Loice''s developer surface includes authentication, pricing, getting-started guide, documentation, API reference, and 21 more developer resources.'
plans:
- name: Loice Plans Pricing
  plan_count: 5
  slug: loice-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Loice API Rules
  rule_count: 52
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 9
  slug: loice-rules
score:
  band: developing
  composite: 50.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 15.1
      score: 17.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.12
  coverage:
    artifact_dirs: 21
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 73.5
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Loice Authentication
  slug: loice-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Loice Domain Security
  slug: loice-domain-security
  summary_line: TLSv1.3 · DMARC
slug: loice
tags:
- Artificial Intelligence
- Lead Generation
- Marketing
- Sales Automation
- Data Enrichment
website: https://loice.ai/
---
