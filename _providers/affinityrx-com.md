---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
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
  score: 66.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: AffinityRx Agentic Access
  operation_count: 18
  slug: affinityrx-com-agentic-access
  summary_line: 18 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.affinityrx.com
  baseurl_source: declared
  description: The organization and mode that the API key acts for.
  name: AffinityRx Account API
  slug: affinityrx-com-account-api
- baseURL: https://api.affinityrx.com
  baseurl_source: declared
  description: Tell Affinity about a wrong or unclear response or page.
  name: AffinityRx Feedback API
  slug: affinityrx-com-feedback-api
- baseURL: https://api.affinityrx.com
  baseurl_source: declared
  description: The medications a practice can order, with prices and shipping options.
  name: AffinityRx Medications API
  slug: affinityrx-com-medications-api
- baseURL: https://api.affinityrx.com
  baseurl_source: declared
  description: Create, find and cancel orders.
  name: AffinityRx Orders API
  slug: affinityrx-com-orders-api
- baseURL: https://api.affinityrx.com
  baseurl_source: declared
  description: Create, find and update practices.
  name: AffinityRx Practices API
  slug: affinityrx-com-practices-api
- baseURL: https://api.affinityrx.com
  baseurl_source: declared
  description: Endpoints that receive signed order events.
  name: AffinityRx Webhooks API
  slug: affinityrx-com-webhooks-api
artifact_total: 20
asyncapis:
- description: ''
  name: Affinityrx Com Webhooks
  slug: affinityrx-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/affinityrx-com/capabilities/affinityrx-com-capability-edges.yml
  title: AffinityRx Business Capability Map
  type: CapabilityMap
  url: capabilities/affinityrx-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/affinityrx-com/agentic-access/affinityrx-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/affinityrx-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/affinityrx-com/plans/affinityrx-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/affinityrx-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/affinityrx-com/rules/affinityrx-com-rules.yml
  title: ''
  type: Spectral
  url: rules/affinityrx-com-rules.yml
- group: design
  href: https://artifacts.apis.io/affinityrx-com/json-ld/affinityrx-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/affinityrx-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/affinityrx-com/vocabulary/affinityrx-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/affinityrx-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/affinityrx-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/affinityrx-com/asyncapi/affinityrx-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/affinityrx-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/affinityrx-com/data-model/affinityrx-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/affinityrx-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/affinityrx-com/changelog/affinityrx-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/affinityrx-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/affinityrx-com/conventions/affinityrx-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/affinityrx-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/affinityrx-com/conventions/affinityrx-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/affinityrx-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/affinityrx-com/authentication/affinityrx-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/affinityrx-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/affinityrx-com/errors/affinityrx-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/affinityrx-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/affinityrx-com/conformance/affinityrx-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/affinityrx-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/affinityrx-com/llms/affinityrx-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/affinityrx-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/affinityrx-com/well-known/affinityrx-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/affinityrx-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/affinityrx-com/hosts/affinityrx-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/affinityrx-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/affinityrx-com/vendors/affinityrx-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/affinityrx-com-vendors.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://affinityrx.com/roadmap
- group: other
  title: ''
  type: Leadership
  url: https://affinityrx.com/team
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.affinityrx.com/changelog
- group: auth
  href: https://artifacts.apis.io/affinityrx-com/security/affinityrx-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/affinityrx-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://affinityrx.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.affinityrx.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.affinityrx.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.affinityrx.com/guides
- group: operate
  title: ''
  type: Support
  url: https://affinityrx.com/contact
- group: company
  title: ''
  type: Blog
  url: https://affinityrx.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://affinityrx.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://affinityrx.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://affinityrx.com/legal/privacy
created: '2026-11-22'
description: AffinityRx provides a compounding pharmacy ordering platform that lets clinics, medspas, telehealth brands and telehealth platforms order compounded medications through a single dashboard or API. The service connects users with a vetted network of over 30 compounding pharmacies, offering 5,000+ SKUs and shipping to all 50 states and DC. Joining is free with no subscription or minimum order requirements.
json_schemas:
- name: Fill
  property_count: 5
  slug: affinityrx-com-fill
- name: Medication
  property_count: 23
  slug: affinityrx-com-medication
- name: OrderInput
  property_count: 7
  slug: affinityrx-com-order-input
- name: Order
  property_count: 19
  slug: affinityrx-com-order
- name: OrderSearch
  property_count: 11
  slug: affinityrx-com-order-search
- name: PracticeAddressInput
  property_count: 5
  slug: affinityrx-com-practice-address-input
jsonld:
- class_count: 43
  name: Affinityrx Com Context
  property_count: 98
  slug: affinityrx-com-context
layout: provider
modified: '2026-11-22'
name: AffinityRx
nav: Providers
network: true
overview: 'AffinityRx publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Feedback API, Medications API, and 3 more. Tagged areas include Company, Pharmacy, Health, Compounding, and Telehealth.


  The AffinityRx catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  AffinityRx''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 25 more developer resources.'
plans:
- name: AffinityRx Plans Pricing
  plan_count: 5
  slug: affinityrx-com-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: AffinityRx API Rules
  rule_count: 75
  severity_counts:
    error: 70
    hint: 0
    info: 4
    warn: 1
  slug: affinityrx-com-rules
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 12.1
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.92
  coverage:
    artifact_dirs: 27
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 79.9
    developer_ergonomics: 48.3
    discoverability: 71.4
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/affinityrx-com/affinityrx-com-2026-12-08T091444.png
security:
- kind: authentication
  name: AffinityRx Authentication
  slug: affinityrx-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AffinityRx Domain Security
  slug: affinityrx-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: orders
  slug: affinityrx-com-orders-skill
  url: https://artifacts.apis.io/affinityrx-com/skills/affinityrx-com-orders-skill.md
slug: affinityrx-com
tags:
- Company
- Pharmacy
- Health
- Compounding
- Telehealth
website: https://affinityrx.com
---
