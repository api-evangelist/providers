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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Formgong provides a form submission API documented at the Docs page.
  name: Formgong API
  slug: formgong-api
- description: 'Formgong API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Formgong API
  slug: formgong-com-api
artifact_total: 12
asyncapis:
- description: ''
  name: Formgong Com Webhooks
  slug: formgong-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/formgong-com/plans/formgong-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/formgong-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/formgong-com/rules/formgong-com-rules.yml
  title: ''
  type: Spectral
  url: rules/formgong-com-rules.yml
- group: design
  href: https://artifacts.apis.io/formgong-com/json-ld/formgong-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/formgong-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/formgong-com/vocabulary/formgong-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/formgong-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/formgong-com/asyncapi/formgong-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/formgong-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/formgong-com/data-model/formgong-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/formgong-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/formgong-com/changelog/formgong-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/formgong-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/formgong-com/security/formgong-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/formgong-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/formgong-com/conformance/formgong-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/formgong-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/formgong-com/llms/formgong-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/formgong-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/formgong-com/well-known/formgong-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/formgong-com-security.txt
- group: agent
  href: https://artifacts.apis.io/formgong-com/well-known/formgong-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/formgong-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/formgong-com/hosts/formgong-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/formgong-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/formgong-com/vendors/formgong-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/formgong-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://formgong.com/en/integrations/webhooks/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://formgong.com/en/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://formgong.com/en/privacy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://formgong.com/en/whats-new/
- group: start
  title: ''
  type: GettingStarted
  url: https://formgong.com/en/blog/github-pages-contact-form
- group: auth
  href: https://artifacts.apis.io/formgong-com/security/formgong-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/formgong-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/formgong-com/security/formgong-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formgong-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://formgong.com/
- group: docs
  title: ''
  type: Documentation
  url: https://formgong.com/en/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://formgong.com/en/pricing/
- group: company
  title: ''
  type: Blog
  url: https://formgong.com/en/blog/
- group: operate
  title: ''
  type: Support
  url: https://formgong.com/en/support/
coverage:
  checked: '2026-11-08'
  detail: Documentation is HTML only and provides no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://formgong.com/en/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Formgong provides a no‑backend form solution that forwards website lead submissions directly to Telegram and email. Users can embed forms on any site, with integrations for WordPress, Tilda, Wix, Shopify and custom HTML. The service offers 250 free submissions per month, EU data jurisdiction, and AI‑assisted chat support. Documentation covers form builder, templates, reviews, and webhook integrations, all accessible without sign‑up.
image: https://formgong.com/og.png
json_schemas:
- name: PostApiOrdersCancelRequest
  property_count: 3
  slug: formgong-com-post-api-orders-cancel-request
- name: PostApiOrdersRequest
  property_count: 9
  slug: formgong-com-post-api-orders-request
- name: PostSubmitRequest
  property_count: 8
  slug: formgong-com-post-submit-request
- name: PostSubmitResponse
  property_count: 2
  slug: formgong-com-post-submit-response
jsonld:
- class_count: 4
  name: Formgong Com Context
  property_count: 18
  slug: formgong-com-context
layout: provider
modified: '2026-11-08'
name: Formgong
nav: Providers
network: true
overview: 'Formgong is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Form Builder, No Backend, Telegram Integration, Email Integration, and EU Data Jurisdiction.


  The Formgong catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Formgong''s developer surface includes changelog, getting-started guide, documentation, pricing, engineering blog, support, and 20 more developer resources.'
plans:
- name: Formgong Plans Pricing
  plan_count: 4
  slug: formgong-com-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Formgong API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: formgong-com-rules
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 37.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.11
  coverage:
    artifact_dirs: 22
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 30.4
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.1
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
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/formgong-com/formgong-com-2026-12-08T210503.png
security:
- kind: domain-security
  name: Formgong Domain Security
  slug: formgong-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Formgong Vulnerability Disclosure
  slug: formgong-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: formgong-com
tags:
- Form Builder
- No Backend
- Telegram Integration
- Email Integration
- EU Data Jurisdiction
- Software-as-a-Service
website: https://formgong.com/
---
