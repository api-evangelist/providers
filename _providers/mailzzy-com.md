---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://services.softsages.com/crm/api/v1/mailzzy
  baseurl_source: declared
  description: 'Mailzzy API as documented publicly: 25 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: Mailzzy API
  slug: mailzzy-com-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/mailzzy-com/capabilities/mailzzy-com-capability-edges.yml
  title: Mailzzy Business Capability Map
  type: CapabilityMap
  url: capabilities/mailzzy-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/mailzzy-com/plans/mailzzy-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mailzzy-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mailzzy-com/rules/mailzzy-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mailzzy-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mailzzy-com/json-ld/mailzzy-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mailzzy-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/mailzzy-com/vocabulary/mailzzy-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mailzzy-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mailzzy-com/data-model/mailzzy-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mailzzy-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/mailzzy-com/conformance/mailzzy-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mailzzy-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mailzzy-com/llms/mailzzy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mailzzy-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mailzzy-com/well-known/mailzzy-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mailzzy-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mailzzy-com/hosts/mailzzy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mailzzy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mailzzy-com/vendors/mailzzy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mailzzy-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://mailzzy.com/help/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mailzzy.com
- group: auth
  title: ''
  type: Security
  url: https://mailzzy.com/help/security/
- group: start
  title: ''
  type: GettingStarted
  url: https://mailzzy.com/help/getting-started/
- group: auth
  href: https://artifacts.apis.io/mailzzy-com/security/mailzzy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailzzy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mailzzy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://mailzzy.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://mailzzy.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mailzzy.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mailzzy.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://mailzzy.com/blogs/
created: '2026-11-17'
description: Mailzzy provides an email marketing and automation platform designed for businesses of all sizes. It offers a user‑friendly drag‑and‑drop email editor, AI‑assisted subject line generation, audience segmentation, tagging, and detailed reporting. Users can start with a free trial, then choose affordable paid plans that scale with contact volume. The service includes integrations, a knowledge base, and 24/7 support, aiming to simplify campaign creation and improve deliverability.
image: https://cdn.softsages.com/mailzzy/mailzzy-og-image.png
json_schemas:
- name: DeleteContactsIdListsListidResponse
  property_count: 16
  slug: mailzzy-com-delete-contacts-id-lists-listid-response
- name: GetCrmApiV1MailzzyMeResponse
  property_count: 5
  slug: mailzzy-com-get-crm-api-v1-mailzzy-me-response
- name: PostContactsIdListsListidResponse
  property_count: 16
  slug: mailzzy-com-post-contacts-id-lists-listid-response
- name: PostContactsIdUnsubscribeResponse
  property_count: 16
  slug: mailzzy-com-post-contacts-id-unsubscribe-response
- name: PostContactsResponse
  property_count: 16
  slug: mailzzy-com-post-contacts-response
- name: PostWebhooksResponse
  property_count: 12
  slug: mailzzy-com-post-webhooks-response
jsonld:
- class_count: 30
  name: Mailzzy Com Context
  property_count: 47
  slug: mailzzy-com-context
layout: provider
modified: '2026-11-17'
name: Mailzzy
nav: Providers
network: true
overview: 'Mailzzy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Email Marketing, Automation, A/B Testing, Templates, and Accessibility.


  The Mailzzy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mailzzy''s developer surface includes support, getting-started guide, documentation, pricing, engineering blog, and 17 more developer resources.'
plans:
- name: Mailzzy Plans Pricing
  plan_count: 3
  slug: mailzzy-com-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Mailzzy API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 2
  slug: mailzzy-com-rules
score:
  band: thin
  composite: 39.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 37.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.26
  coverage:
    artifact_dirs: 21
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 39.3
  provenance:
    conformance: first-party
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
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mailzzy-com/mailzzy-com-2026-12-08T225825.png
security:
- kind: domain-security
  name: Mailzzy Domain Security
  slug: mailzzy-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mailzzy-com
tags:
- Email Marketing
- Automation
- A/B Testing
- Templates
- Accessibility
website: https://mailzzy.com/
---
