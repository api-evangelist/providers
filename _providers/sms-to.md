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
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 18.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: SMS.to offers a RESTful API for sending messages, managing contacts, and accessing reports as documented in the developer portal.
  name: SMS.to API
  slug: smsto-api
- baseURL: https://api.sms.to
  baseurl_source: declared
  description: 'SMS.to API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: SMS.to API
  slug: sms-to-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/sms-to/capabilities/sms-to-capability-edges.yml
  title: SMS.to Business Capability Map
  type: CapabilityMap
  url: capabilities/sms-to-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/sms-to/plans/sms-to-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sms-to-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sms-to/rules/sms-to-rules.yml
  title: ''
  type: Spectral
  url: rules/sms-to-rules.yml
- group: design
  href: https://artifacts.apis.io/sms-to/json-ld/sms-to-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sms-to-context.jsonld
- group: design
  href: https://artifacts.apis.io/sms-to/vocabulary/sms-to-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sms-to-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sms-to/data-model/sms-to-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sms-to-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://sms.to/gdpr-compliance/
- group: design
  href: https://artifacts.apis.io/sms-to/conformance/sms-to-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sms-to-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sms-to/llms/sms-to-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sms-to-llms.txt
- group: other
  href: https://artifacts.apis.io/sms-to/hosts/sms-to-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sms-to-hosts.yml
- group: other
  href: https://artifacts.apis.io/sms-to/vendors/sms-to-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sms-to-vendors.yml
- group: build
  href: https://artifacts.apis.io/sms-to/packages/sms-to-packages.yml
  title: ''
  type: SDKs
  url: packages/sms-to-packages.yml
- group: build
  href: https://artifacts.apis.io/sms-to/packages/sms-to-packages.yml
  title: ''
  type: Packages
  url: packages/sms-to-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sms.to/
- group: start
  title: ''
  type: Login
  url: https://app.sms.to/login
- group: auth
  href: https://artifacts.apis.io/sms-to/security/sms-to-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sms-to-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sms-to/security/sms-to-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sms-to-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sms.to/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.sms.to/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sms.to/api/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sms.to/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://sms.to/pricing/
- group: operate
  title: ''
  type: Support
  url: https://support.sms.to/support/solutions
- group: company
  title: ''
  type: Blog
  url: https://blog.sms.to
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/orgs/intergo
- group: commercial
  title: ''
  type: Pricing
  url: https://sms.to/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sms.to/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sms.to/privacy-policy/
created: '2026-11-16'
description: SMS.to provides a cloud communications platform enabling businesses to send SMS, Viber, WhatsApp, RCS, and Telegram messages via API or web interface. It offers features such as shortlink tracking, shortcodes, team management, opt‑out/opt‑in handling, bulk messaging, marketing tools, and integration with various channels. The service includes HLR & MNP lookup, multi‑factor authentication verification APIs, and comprehensive pricing plans. SMS.to emphasizes security, compliance, and reliable delivery worldwide.
image: https://sms.to/wp-content/uploads/2023/12/smsto-logo.svg
json_schemas:
- name: GetV2CampaignsIdResponse
  property_count: 20
  slug: sms-to-get-v2-campaigns-id-response
- name: GetV2CampaignsResponse
  property_count: 10
  slug: sms-to-get-v2-campaigns-response
- name: GetV2MessagesResponse
  property_count: 2
  slug: sms-to-get-v2-messages-response
jsonld:
- class_count: 3
  name: Sms To Context
  property_count: 30
  slug: sms-to-context
layout: provider
modified: '2026-11-16'
name: SMS.to
nav: Providers
network: true
overview: 'SMS.to is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include SMS, Messaging API, Omnichannel Messaging, Bulk SMS, and Verification.


  The SMS.to catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SMS.to''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 22 more developer resources.'
plans:
- name: SMS.to Plans Pricing
  plan_count: 1
  slug: sms-to-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: SMS.to API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: sms-to-rules
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 20.4
      score: 15.2
      weight: 0.15
    base: 39.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.36
  coverage:
    artifact_dirs: 20
    catalog_earned: 67.8
    catalog_earned_first_party: 8.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.4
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
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SMS.to Domain Security
  slug: sms-to-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: SMS.to Trust Center
  slug: sms-to-trust-center
  summary_line: ISO 27001, GDPR
slug: sms-to
tags:
- SMS
- Messaging API
- Omnichannel Messaging
- Bulk SMS
- Verification
- HLR
- Viber Messaging
website: https://sms.to/
---
