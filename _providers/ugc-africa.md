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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: UGC provides a performance‑based ad network API documented at the developer portal.
  name: UGC API
  slug: ugc-api
- baseURL: https://api.ugc.africa
  baseurl_source: declared
  description: UGC API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: UGC API
  slug: ugc-africa-api
artifact_total: 13
asyncapis:
- description: ''
  name: Ugc Africa Webhooks
  slug: ugc-africa-webhooks
common:
- group: design
  href: https://artifacts.apis.io/ugc-africa/rules/ugc-africa-rules.yml
  title: ''
  type: Spectral
  url: rules/ugc-africa-rules.yml
- group: design
  href: https://artifacts.apis.io/ugc-africa/json-ld/ugc-africa-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ugc-africa-context.jsonld
- group: design
  href: https://artifacts.apis.io/ugc-africa/vocabulary/ugc-africa-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ugc-africa-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ugc-africa/asyncapi/ugc-africa-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ugc-africa-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ugc-africa/data-model/ugc-africa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ugc-africa-data-model.yml
- group: design
  href: https://artifacts.apis.io/ugc-africa/conventions/ugc-africa-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ugc-africa-conventions.yml
- group: design
  href: https://artifacts.apis.io/ugc-africa/conventions/ugc-africa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ugc-africa-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ugc-africa/authentication/ugc-africa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ugc-africa-authentication.yml
- group: design
  href: https://artifacts.apis.io/ugc-africa/conformance/ugc-africa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ugc-africa-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ugc-africa/llms/ugc-africa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ugc-africa-llms.txt
- group: auth
  href: https://artifacts.apis.io/ugc-africa/well-known/ugc-africa-developer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ugc-africa-developer-security.txt
- group: agent
  href: https://artifacts.apis.io/ugc-africa/well-known/ugc-africa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ugc-africa-well-known.yml
- group: other
  href: https://artifacts.apis.io/ugc-africa/hosts/ugc-africa-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ugc-africa-hosts.yml
- group: other
  href: https://artifacts.apis.io/ugc-africa/vendors/ugc-africa-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ugc-africa-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://ugc.africa/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ugc.africa/
- group: start
  title: ''
  type: Login
  url: https://ugc.africa/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ugc.africa
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.ugc.africa/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developer.ugc.africa/llms.txt
- group: auth
  href: https://artifacts.apis.io/ugc-africa/security/ugc-africa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ugc-africa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ugc.africa/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ugc.africa/
- group: commercial
  title: ''
  type: Pricing
  url: https://ugc.africa/en/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ugc.africa/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ugc.africa/en/privacy
- group: company
  title: ''
  type: Blog
  url: https://ugc.africa/blog
coverage:
  checked: '2026-11-27'
  detail: Developer documentation is a JavaScript‑rendered site with no machine‑readable OpenAPI spec discovered.
  evidence:
  - status: 200
    url: https://developer.ugc.africa/docs/api/overview
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: UGC operates a performance‑based human ad network that connects brands with everyday creators. Brands fund campaigns and creators broadcast approved assets on their own social feeds, earning a flat fee or per‑thousand verified views. The platform supports global payouts, low entry barriers, and real‑time verification of reach, aiming to close the gap between advertisers and the creator economy.
image: https://ugc.africa/ugc-image.png
json_schemas:
- name: GetDeveloperApiKeysResponse
  property_count: 7
  slug: ugc-africa-get-developer-api-keys-response
- name: GetPartnersApiKeysResponse
  property_count: 7
  slug: ugc-africa-get-partners-api-keys-response
- name: PostApiAutomationActionsCampaignsIdFundRequest
  property_count: 4
  slug: ugc-africa-post-api-automation-actions-campaigns-id-fund-request
- name: PostApiAutomationActionsCampaignsRequest
  property_count: 15
  slug: ugc-africa-post-api-automation-actions-campaigns-request
- name: PostAutomationWebhooksSyncEndpointRequest
  property_count: 2
  slug: ugc-africa-post-automation-webhooks-sync-endpoint-request
- name: PostDeveloperApiKeysResponse
  property_count: 6
  slug: ugc-africa-post-developer-api-keys-response
jsonld:
- class_count: 25
  name: Ugc Africa Context
  property_count: 39
  slug: ugc-africa-context
layout: provider
modified: '2026-11-27'
name: UGC
nav: Providers
network: true
overview: 'UGC is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, Creator Economy, Performance Marketing, API Platform, and Africa.


  The UGC catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  UGC''s developer surface includes authentication, support, getting-started guide, API reference, documentation, pricing, engineering blog, and 20 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: UGC API Rules
  rule_count: 46
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 3
  slug: ugc-africa-rules
score:
  band: developing
  composite: 43.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 41.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.48
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 55.8
    discoverability: 75.0
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: UGC Authentication
  slug: ugc-africa-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: UGC Domain Security
  slug: ugc-africa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ugc-africa
tags:
- Advertising
- Creator Economy
- Performance Marketing
- API Platform
- Africa
- Company
website: https://ugc.africa/
---
