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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 21.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.spryng.nl
  baseurl_source: declared
  description: 'Spryng API as documented publicly: 11 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: Spryng API
  slug: spryng-api
artifact_total: 13
asyncapis:
- description: ''
  name: Spryng Webhooks
  slug: spryng-webhooks
common:
- group: other
  href: https://artifacts.apis.io/spryng/capabilities/spryng-capability-edges.yml
  title: Spryng Business Capability Map
  type: CapabilityMap
  url: capabilities/spryng-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/spryng/rules/spryng-rules.yml
  title: ''
  type: Spectral
  url: rules/spryng-rules.yml
- group: design
  href: https://artifacts.apis.io/spryng/json-ld/spryng-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spryng-context.jsonld
- group: design
  href: https://artifacts.apis.io/spryng/vocabulary/spryng-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spryng-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/spryng/asyncapi/spryng-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/spryng-webhooks.yml
- group: design
  href: https://artifacts.apis.io/spryng/data-model/spryng-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spryng-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.spryng.nl/security/
- group: auth
  href: https://artifacts.apis.io/spryng/authentication/spryng-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spryng-authentication.yml
- group: design
  href: https://artifacts.apis.io/spryng/conformance/spryng-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spryng-conformance.yml
- group: agent
  href: https://artifacts.apis.io/spryng/llms/spryng-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spryng-llms.txt
- group: other
  href: https://artifacts.apis.io/spryng/hosts/spryng-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spryng-hosts.yml
- group: other
  href: https://artifacts.apis.io/spryng/vendors/spryng-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spryng-vendors.yml
- group: build
  href: https://artifacts.apis.io/spryng/packages/spryng-packages.yml
  title: ''
  type: SDKs
  url: packages/spryng-packages.yml
- group: build
  href: https://artifacts.apis.io/spryng/packages/spryng-packages.yml
  title: ''
  type: Packages
  url: packages/spryng-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.spryng.nl/
- group: auth
  title: ''
  type: Security
  url: https://www.spryng.nl/security/
- group: company
  title: ''
  type: Newsroom
  url: https://www.spryng.nl/en/news/
- group: start
  title: ''
  type: Login
  url: https://www.spryng.nl/log-in/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Spryng
- group: auth
  href: https://artifacts.apis.io/spryng/security/spryng-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/spryng-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/spryng/security/spryng-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spryng-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.spryng.nl/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.spryng.nl/home
- group: docs
  title: ''
  type: Documentation
  url: https://docs.spryngsms.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.spryngsms.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.spryng.nl/en/
- group: operate
  title: ''
  type: Support
  url: https://www.spryng.nl/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.spryng.nl/nieuws/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.spryng.nl/tarieven/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://enhancedsupport.spryng.nl/privacyverklaring/
coverage:
  checked: '2026-11-16'
  detail: Developer portal pages render via JavaScript and contain no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://developer.spryng.nl/home
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: Spryng provides cloud‑based SMS, RCS and WhatsApp messaging services across Europe. As the only provider certified with ISO 27001 and NEN 7510, it serves sectors such as healthcare, logistics, e‑commerce and finance. The platform offers a Messaging API, Voice API, and various integrations, enabling businesses to send transactional and marketing messages, manage contacts, and track delivery. Spryng emphasizes security, compliance, and high deliverability, positioning itself as a leading communications solution for enterprises.
image: https://www.spryng.nl/wp-content/uploads/FINAL-WEBSITE-TEMPLATES-7.png
json_schemas:
- name: PostV2ContactsRequest
  property_count: 6
  slug: spryng-post-v2-contacts-request
- name: PostV2OptoutRequest
  property_count: 3
  slug: spryng-post-v2-optout-request
- name: PostV2OptoutResponse
  property_count: 3
  slug: spryng-post-v2-optout-response
- name: PostV2TemplatesRequest
  property_count: 5
  slug: spryng-post-v2-templates-request
- name: PostV3TemplatesRequest
  property_count: 6
  slug: spryng-post-v3-templates-request
- name: PostV3TemplatesResponse
  property_count: 3
  slug: spryng-post-v3-templates-response
jsonld:
- class_count: 9
  name: Spryng Context
  property_count: 22
  slug: spryng-context
layout: provider
modified: '2026-11-16'
name: Spryng
nav: Providers
network: true
overview: 'Spryng is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Messaging, SMS, RCS, WhatsApp Business, and Voice API.


  The Spryng catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Spryng''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 23 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Spryng API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: spryng-rules
score:
  band: developing
  composite: 42.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 20.4
      score: 21.6
      weight: 0.15
    base: 42.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.29
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 53.5
    discoverability: 75.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.3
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
    score: 21.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Spryng Authentication
  slug: spryng-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Spryng Domain Security
  slug: spryng-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Spryng Trust Center
  slug: spryng-trust-center
  summary_line: ISO 27001, GDPR
slug: spryng
tags:
- Messaging
- SMS
- RCS
- WhatsApp Business
- Voice API
website: https://www.spryng.nl/
---
