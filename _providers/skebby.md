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
- description: Skebby provides a REST API for sending SMS, managing contacts, and retrieving message history. Documentation is available at the developer portal.
  name: Skebby REST API
  slug: skebby-rest-api
- baseURL: https://api.skebby.it
  baseurl_source: declared
  description: 'Skebby API as documented publicly: 71 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: Skebby API
  slug: skebby-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/skebby/capabilities/skebby-capability-edges.yml
  title: Skebby Business Capability Map
  type: CapabilityMap
  url: capabilities/skebby-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/skebby/rules/skebby-rules.yml
  title: ''
  type: Spectral
  url: rules/skebby-rules.yml
- group: design
  href: https://artifacts.apis.io/skebby/json-ld/skebby-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/skebby-context.jsonld
- group: design
  href: https://artifacts.apis.io/skebby/vocabulary/skebby-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/skebby-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/skebby/data-model/skebby-data-model.yml
  title: ''
  type: DataModel
  url: data-model/skebby-data-model.yml
- group: design
  href: https://artifacts.apis.io/skebby/conformance/skebby-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skebby-conformance.yml
- group: agent
  href: https://artifacts.apis.io/skebby/llms/skebby-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skebby-llms.txt
- group: other
  href: https://artifacts.apis.io/skebby/hosts/skebby-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skebby-hosts.yml
- group: other
  href: https://artifacts.apis.io/skebby/vendors/skebby-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skebby-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.skebby.it/
- group: auth
  href: https://artifacts.apis.io/skebby/security/skebby-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skebby-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.skebby.it/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.skebby.it/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.skebby.it/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.skebby.it/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.skebby.it/action/free-trial/
- group: operate
  title: ''
  type: Support
  url: https://help.skebby.it/
- group: company
  title: ''
  type: Blog
  url: https://www.skebby.it/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.skebby.it/prezzi/pacchetti-invio-sms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.skebby.it/wp-content/uploads/Informativa-Privacy-Estesa-SKEBBY.pdf
coverage:
  checked: '2026-11-16'
  detail: Developer portal pages are HTML and the OpenAPI spec URLs return Access Denied (403), providing no machine‑readable contract.
  evidence:
  - status: 403
    url: https://developers.skebby.it/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: 'Skebby is a company surfaced via the API Evangelist harvest backlog (source: new-submission) and added to the network as a stub for full-pipeline profiling.'
image: https://www.skebby.it/wp-content/uploads/SMS.png
json_schemas:
- name: PostApiV10RestAliasRequest
  property_count: 11
  slug: skebby-post-api-v10-rest-alias-request
- name: PostApiV10RestParamsmsRequest
  property_count: 9
  slug: skebby-post-api-v10-rest-paramsms-request
- name: PostApiV10RestSmsRequest
  property_count: 7
  slug: skebby-post-api-v10-rest-sms-request
- name: PostApiV10RestSmstogroupsRequest
  property_count: 7
  slug: skebby-post-api-v10-rest-smstogroups-request
- name: PostApiV10RestSubaccountRequest
  property_count: 23
  slug: skebby-post-api-v10-rest-subaccount-request
- name: PutApiV10RestSubaccountUserparamSubaccountIdRequest
  property_count: 23
  slug: skebby-put-api-v10-rest-subaccount-userparam-subaccount-id-request
jsonld:
- class_count: 30
  name: Skebby Context
  property_count: 73
  slug: skebby-context
layout: provider
modified: '2026-11-16'
name: Skebby
nav: Providers
network: true
overview: 'Skebby is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SMS, Messaging, Italy, and Marketing.


  The Skebby catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Skebby''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 14 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Skebby API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: skebby-rules
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 20.4
      score: 8.1
      weight: 0.15
    base: 30.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.85
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 44.2
    discoverability: 64.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.8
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
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Skebby Domain Security
  slug: skebby-domain-security
  summary_line: TLSv1.3 · DMARC
slug: skebby
tags:
- Company
- SMS
- Messaging
- Italy
- Marketing
website: https://www.skebby.it/
---
