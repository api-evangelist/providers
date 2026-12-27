---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public API for email finding and verification services. Documentation is at the developer portal but no machine‑readable contract was found.
  name: Voila Norbert API
  slug: voila-norbert-api-2
- description: 'Voila Norbert API as documented publicly: 39 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: Voila Norbert API
  slug: voila-norbert-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/voila-norbert/plans/voila-norbert-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/voila-norbert-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/voila-norbert/rules/voila-norbert-rules.yml
  title: ''
  type: Spectral
  url: rules/voila-norbert-rules.yml
- group: design
  href: https://artifacts.apis.io/voila-norbert/json-ld/voila-norbert-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/voila-norbert-context.jsonld
- group: design
  href: https://artifacts.apis.io/voila-norbert/vocabulary/voila-norbert-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/voila-norbert-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/voila-norbert/data-model/voila-norbert-data-model.yml
  title: ''
  type: DataModel
  url: data-model/voila-norbert-data-model.yml
- group: design
  href: https://artifacts.apis.io/voila-norbert/conformance/voila-norbert-conformance.yml
  title: ''
  type: Conformance
  url: conformance/voila-norbert-conformance.yml
- group: other
  href: https://artifacts.apis.io/voila-norbert/hosts/voila-norbert-hosts.yml
  title: ''
  type: Hosts
  url: hosts/voila-norbert-hosts.yml
- group: other
  href: https://artifacts.apis.io/voila-norbert/vendors/voila-norbert-vendors.yml
  title: ''
  type: Vendors
  url: vendors/voila-norbert-vendors.yml
- group: auth
  href: https://artifacts.apis.io/voila-norbert/security/voila-norbert-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voila-norbert-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://voilanorbert.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.voilanorbert.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.voilanorbert.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.voilanorbert.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.voilanorbert.com/api/
- group: company
  title: ''
  type: Blog
  url: https://www.voilanorbert.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.voilanorbert.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.voilanorbert.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.voilanorbert.com/privacy-policy/
coverage:
  checked: '2026-11-16'
  detail: Documentation pages exist but no OpenAPI/Swagger spec was found after probing common locations.
  evidence:
  - status: 404
    url: https://api.voilanorbert.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: Voila Norbert provides an email finding service that helps users discover verified email addresses for individuals and companies. The platform offers tools for email verification, outreach sequences, enrichment, and warm‑up, targeting sales, recruiting, PR, and content‑marketing professionals. It supplies a public API for programmatic access, free tier limits, and paid plans for higher volume needs.
json_schemas:
- name: DeleteAvatarB58D13722F80Bead69D9A4F9Ae208020Response
  property_count: 15
  slug: voila-norbert-delete-avatar-b58-d13722-f80-bead69-d9-a4-f9-ae208020-response
- name: GetAccountOrganizationResponse
  property_count: 13
  slug: voila-norbert-get-account-organization-response
- name: GetExampleComResponse
  property_count: 9
  slug: voila-norbert-get-example-com-response
- name: GetOrganizationRetrieveResponse
  property_count: 15
  slug: voila-norbert-get-organization-retrieve-response
- name: PostExampleComResponse
  property_count: 9
  slug: voila-norbert-post-example-com-response
- name: PostMassivesSearchRequest
  property_count: 7
  slug: voila-norbert-post-massives-search-request
jsonld:
- class_count: 30
  name: Voila Norbert Context
  property_count: 55
  slug: voila-norbert-context
layout: provider
modified: '2026-11-15'
name: Voila Norbert
nav: Providers
network: true
overview: 'Voila Norbert is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Email Finder, Email Verification, Data Enrichment, Lead Generation, and B2B Sales.


  The Voila Norbert catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Voila Norbert''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, and 13 more developer resources.'
plans:
- name: Voila Norbert Plans Pricing
  plan_count: 7
  slug: voila-norbert-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Voila Norbert API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: voila-norbert-rules
score:
  band: thin
  composite: 33.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 33.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.05
  coverage:
    artifact_dirs: 19
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 39.5
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Voila Norbert Domain Security
  slug: voila-norbert-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: voila-norbert
tags:
- Email Finder
- Email Verification
- Data Enrichment
- Lead Generation
- B2B Sales
website: https://voilanorbert.com/
---
