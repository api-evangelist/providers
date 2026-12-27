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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 30.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Fax API | eFax Enterprise Fax API For High-Volume Faxing
  name: eFax Fax API
  slug: efax-fax-api
- description: 'eFax API as documented publicly: 16 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: eFax API
  slug: efax-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/efax/capabilities/efax-capability-edges.yml
  title: eFax Business Capability Map
  type: CapabilityMap
  url: capabilities/efax-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/efax/plans/efax-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/efax-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/efax/rules/efax-rules.yml
  title: ''
  type: Spectral
  url: rules/efax-rules.yml
- group: design
  href: https://artifacts.apis.io/efax/json-ld/efax-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/efax-context.jsonld
- group: design
  href: https://artifacts.apis.io/efax/vocabulary/efax-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/efax-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/efax/data-model/efax-data-model.yml
  title: ''
  type: DataModel
  url: data-model/efax-data-model.yml
- group: design
  href: https://artifacts.apis.io/efax/conformance/efax-conformance.yml
  title: ''
  type: Conformance
  url: conformance/efax-conformance.yml
- group: agent
  href: https://artifacts.apis.io/efax/llms/efax-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/efax-llms.txt
- group: agent
  href: https://artifacts.apis.io/efax/well-known/efax-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/efax-well-known.yml
- group: other
  href: https://artifacts.apis.io/efax/hosts/efax-hosts.yml
  title: ''
  type: Hosts
  url: hosts/efax-hosts.yml
- group: other
  href: https://artifacts.apis.io/efax/vendors/efax-vendors.yml
  title: ''
  type: Vendors
  url: vendors/efax-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.efax.com/features/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.efax.com/news
- group: start
  title: ''
  type: GettingStarted
  url: https://www.efax.com/efax-help-center/getting-started
- group: auth
  href: https://artifacts.apis.io/efax/security/efax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/efax-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.efax.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.efax.com/integrations/
- group: docs
  title: ''
  type: APIReference
  url: https://www.efax.com/integrations/fax-api
- group: docs
  title: ''
  type: Documentation
  url: https://www.efax.com/resources/
- group: operate
  title: ''
  type: Support
  url: https://www.efax.com/contact/support
- group: company
  title: ''
  type: Blog
  url: https://www.efax.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.efax.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.efax.com/privacy
coverage:
  checked: '2026-11-15'
  detail: No OpenAPI, AsyncAPI, GraphQL or other machine-readable contract found despite public documentation.
  evidence:
  - status: 200
    url: https://www.efax.com/integrations/fax-api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: eFax provides cloud‑based fax services that allow users to send and receive faxes from any device through a secure, HIPAA‑compliant platform. It offers products for individuals, small businesses, enterprises, healthcare organizations, and government agencies, including an API for integration and managed services for workflow optimization. The company emphasizes security, compliance, and data‑extraction automation for regulated industries.
image: https://www.efax.com/wp-content/uploads/2025/11/efax-meta_generic_img_1200x627.jpg
json_schemas:
- name: PostNotificationsPingRequest
  property_count: 1
  slug: efax-post-notifications-ping-request
- name: PostNotificationsPingResponse
  property_count: 6
  slug: efax-post-notifications-ping-response
- name: PostTokensResponse
  property_count: 3
  slug: efax-post-tokens-response
jsonld:
- class_count: 3
  name: Efax Context
  property_count: 9
  slug: efax-context
layout: provider
modified: '2026-11-15'
name: eFax
nav: Providers
network: true
overview: 'eFax is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Fax, Cloud Fax, Healthcare, Government, and Managed Service.


  The eFax catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  eFax''s developer surface includes getting-started guide, API reference, documentation, support, engineering blog, pricing, and 17 more developer resources.'
plans:
- name: eFax Plans Pricing
  plan_count: 3
  slug: efax-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: eFax API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: efax-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 12.1
      score: 17.5
      weight: 0.15
    base: 33.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.26
  coverage:
    artifact_dirs: 19
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 44.2
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 34.3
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: eFax Domain Security
  slug: efax-domain-security
  summary_line: TLSv1.3 · DMARC
slug: efax
tags:
- Fax
- Cloud Fax
- Healthcare
- Government
- Managed Service
- Enterprise
website: https://www.efax.com/
---
