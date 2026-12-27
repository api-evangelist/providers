---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Spot Insurance Agentic Access
  operation_count: 11
  slug: lifebyspot-agentic-access
  summary_line: 11 operations · 9 acting
api_count: 4
apis:
- baseURL: https://api.sandbox.getspot.com
  baseurl_source: declared
  description: Spot Platform Enrollments API
  name: Enrollments
  slug: enrollments
- baseURL: https://api.sandbox.getspot.com
  baseurl_source: declared
  description: Spot Platform Events API
  name: Events
  slug: events
- baseURL: https://api.sandbox.getspot.com
  baseurl_source: declared
  description: The Bearer Token API from Spot Insurance, for bearer token.
  name: Spot Insurance Bearer Token API
  slug: lifebyspot-bearer-token-api
- baseURL: https://api.sandbox.getspot.com
  baseurl_source: declared
  description: The Quote v1 API from Spot Insurance, for quote v1.
  name: Spot Insurance Quote v1 API
  slug: lifebyspot-quote-v1-api
artifact_total: 24
asyncapis:
- description: ''
  name: Lifebyspot Webhooks
  slug: lifebyspot-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/lifebyspot/agentic-access/lifebyspot-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lifebyspot-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lifebyspot/rules/lifebyspot-rules.yml
  title: ''
  type: Spectral
  url: rules/lifebyspot-rules.yml
- group: design
  href: https://artifacts.apis.io/lifebyspot/json-ld/lifebyspot-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lifebyspot-context.jsonld
- group: design
  href: https://artifacts.apis.io/lifebyspot/vocabulary/lifebyspot-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lifebyspot-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lifebyspot/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lifebyspot/asyncapi/lifebyspot-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lifebyspot-webhooks.yml
- group: design
  href: https://artifacts.apis.io/lifebyspot/data-model/lifebyspot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lifebyspot-data-model.yml
- group: auth
  href: https://artifacts.apis.io/lifebyspot/authentication/lifebyspot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lifebyspot-authentication.yml
- group: design
  href: https://artifacts.apis.io/lifebyspot/errors/lifebyspot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lifebyspot-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lifebyspot/conformance/lifebyspot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lifebyspot-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lifebyspot/llms/lifebyspot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lifebyspot-llms.txt
- group: agent
  href: https://artifacts.apis.io/lifebyspot/well-known/lifebyspot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lifebyspot-well-known.yml
- group: other
  href: https://artifacts.apis.io/lifebyspot/hosts/lifebyspot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lifebyspot-hosts.yml
- group: other
  href: https://artifacts.apis.io/lifebyspot/vendors/lifebyspot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lifebyspot-vendors.yml
- group: build
  href: https://artifacts.apis.io/lifebyspot/packages/lifebyspot-packages.yml
  title: ''
  type: SDKs
  url: packages/lifebyspot-packages.yml
- group: build
  href: https://artifacts.apis.io/lifebyspot/packages/lifebyspot-packages.yml
  title: ''
  type: Packages
  url: packages/lifebyspot-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getspot.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getspot.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.getspot.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.getspot.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getspot.com/docs/widget-quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getspot.com/
- group: auth
  href: https://artifacts.apis.io/lifebyspot/security/lifebyspot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lifebyspot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getspot.com
created: '2026-12-05'
description: Spot Insurance provides embedded financial protection solutions for experience‑based businesses, offering refund coverage, travel and injury insurance. The company helps partners streamline operations, protect revenue, and enhance customer trust through API‑driven integrations. Based in Austin, Texas, Spot Insurance serves a global market of active‑lifestyle brands.
image: https://cdn.prod.website-files.com/6660eadca4ef116977bb33ef/6660eadca4ef116977bb343f_Home%20Hero%20Image.webp
json_schemas:
- name: BatchQuoteAcceptRequestDto
  property_count: 4
  slug: lifebyspot-batch-quote-accept-request-dto
- name: BatchQuoteAcceptResponseDto
  property_count: 6
  slug: lifebyspot-batch-quote-accept-response-dto
- name: BatchQuoteDeclineResponseDto
  property_count: 2
  slug: lifebyspot-batch-quote-decline-response-dto
- name: BatchQuoteRequestDto
  property_count: 7
  slug: lifebyspot-batch-quote-request-dto
- name: BatchQuoteResponseDto
  property_count: 9
  slug: lifebyspot-batch-quote-response-dto
- name: BatchRequoteAcceptResponseDto
  property_count: 6
  slug: lifebyspot-batch-requote-accept-response-dto
- name: EnrollmentResultDto
  property_count: 3
  slug: lifebyspot-enrollment-result-dto
- name: EventCancelDto
  property_count: 1
  slug: lifebyspot-event-cancel-dto
- name: EventUpdateDto
  property_count: 2
  slug: lifebyspot-event-update-dto
- name: OAuthTokenRequestDto
  property_count: 2
  slug: lifebyspot-oauth-token-request-dto
- name: OAuthTokenResponseDto
  property_count: 3
  slug: lifebyspot-oauth-token-response-dto
- name: OmniEnrollmentCancelDto
  property_count: 1
  slug: lifebyspot-omni-enrollment-cancel-dto
- name: OmniEnrollmentUpdateDto
  property_count: 7
  slug: lifebyspot-omni-enrollment-update-dto
jsonld:
- class_count: 38
  name: Lifebyspot Context
  property_count: 109
  slug: lifebyspot-context
layout: provider
modified: '2026-12-05'
name: Spot Insurance
nav: Providers
network: true
overview: 'Spot Insurance publishes 4 API contracts indexed on the [APIs.io](https://apis.io/) network, including Enrollments, Events, Bearer Token API, and 1 more. Tagged areas include Company, Insurance, Embedded, and Finance.


  The Spot Insurance catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Spot Insurance''s developer surface includes authentication, engineering blog, API reference, getting-started guide, documentation, and 19 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Spot Insurance API Rules
  rule_count: 55
  severity_counts:
    error: 48
    hint: 0
    info: 4
    warn: 3
  slug: lifebyspot-rules
score:
  band: developing
  composite: 42.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 16.6
      score: 17.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.44
  coverage:
    artifact_dirs: 24
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 75.7
    developer_ergonomics: 50.6
    discoverability: 69.6
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lifebyspot/lifebyspot-2026-12-08T224624.png
security:
- kind: authentication
  name: Spot Insurance Authentication
  slug: lifebyspot-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Spot Insurance Domain Security
  slug: lifebyspot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: lifebyspot-quote-batch-process
  slug: lifebyspot-quote-batch-process
  url: https://artifacts.apis.io/lifebyspot/skills/lifebyspot-quote-batch-process.md
slug: lifebyspot
tags:
- Company
- Insurance
- Embedded
- Finance
website: https://www.getspot.com
---
