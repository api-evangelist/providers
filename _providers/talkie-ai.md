---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Talkie.ai Agentic Access
  operation_count: 24
  slug: talkie-ai-agentic-access
  summary_line: 24 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.talkie.ai
  baseurl_source: declared
  description: Call related operations
  name: Talkie.ai Calls API
  slug: talkie-ai-calls-api
- baseURL: https://api.talkie.ai
  baseurl_source: declared
  description: Contact related operations
  name: Talkie.ai Contacts API
  slug: talkie-ai-contacts-api
- baseURL: https://api.talkie.ai
  baseurl_source: declared
  description: The Data Collection API from Talkie.ai — 2 operation(s) for data collection.
  name: Talkie.ai Data Collection API
  slug: talkie-ai-data-collection-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/talkie-ai/agentic-access/talkie-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/talkie-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/talkie-ai/plans/talkie-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/talkie-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/talkie-ai/rules/talkie-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/talkie-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/talkie-ai/json-ld/talkie-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/talkie-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/talkie-ai/vocabulary/talkie-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/talkie-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/talkie-ai/data-model/talkie-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/talkie-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/talkie-ai/errors/talkie-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/talkie-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/talkie-ai/conformance/talkie-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/talkie-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/talkie-ai/hosts/talkie-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/talkie-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/talkie-ai/vendors/talkie-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/talkie-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://talkie.ai/terms-and-conditions/
- group: auth
  title: ''
  type: Security
  url: https://talkie.ai/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://talkie.ai/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://talkie.ai/pricing/
- group: company
  title: ''
  type: Blog
  url: https://talkie.ai/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.talkie.ai/
- group: auth
  href: https://artifacts.apis.io/talkie-ai/authentication/talkie-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/talkie-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/talkie-ai/security/talkie-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/talkie-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/talkie-ai/security/talkie-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/talkie-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://talkie.ai/
created: '2026-11-15'
description: Talkie.ai provides an AI‑powered medical receptionist that answers patient questions, routes calls, schedules appointments, manages waitlists, sends reminders, and creates patient charts. It is independently audited against SOC 2 Type II and meets HIPAA requirements, offering secure, healthcare‑grade conversation handling for practices of all sizes.
image: https://talkie.ai/app/uploads/2026/04/main-page-og-image-2026.jpg
json_schemas:
- name: CallDetails
  property_count: 10
  slug: talkie-ai-call-details
- name: Call
  property_count: 7
  slug: talkie-ai-call
- name: Contact
  property_count: 10
  slug: talkie-ai-contact
- name: ContactToImport
  property_count: 3
  slug: talkie-ai-contact-to-import
- name: DataCollectionInput
  property_count: 7
  slug: talkie-ai-data-collection-input
- name: DataCollection
  property_count: 10
  slug: talkie-ai-data-collection
jsonld:
- class_count: 11
  name: Talkie Ai Context
  property_count: 39
  slug: talkie-ai-context
layout: provider
modified: '2026-11-15'
name: Talkie.ai
nav: Providers
network: true
overview: 'Talkie.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Calls API, Contacts API, and Data Collection API. Tagged areas include Company, Artificial Intelligence, Healthcare, Medical Receptionist, and HIPAA.


  The Talkie.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Talkie.ai''s developer surface includes pricing, engineering blog, API reference, authentication, and 16 more developer resources.'
plans:
- name: Talkie.ai Plans Pricing
  plan_count: 1
  slug: talkie-ai-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Talkie.ai API Rules
  rule_count: 47
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 2
  slug: talkie-ai-rules
score:
  band: developing
  composite: 41.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.66
      facet: regulatory
      mean: 12.1
      score: 23.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.53
  coverage:
    artifact_dirs: 22
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 64.5
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 41.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Talkie.ai Authentication
  slug: talkie-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Talkie.ai Domain Security
  slug: talkie-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Talkie.ai Trust Center
  slug: talkie-ai-trust-center
  summary_line: trust center published
slug: talkie-ai
tags:
- Company
- Artificial Intelligence
- Healthcare
- Medical Receptionist
- HIPAA
website: https://talkie.ai/
---
