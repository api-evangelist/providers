---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Enrow API provides endpoints for contact data lookup, email verification, and phone number retrieval. Documentation is at the Enrow docs site.
  name: Enrow API
  slug: enrow-api
- baseURL: https://api.enrow.io
  baseurl_source: declared
  description: 'Enrow API as documented publicly: 11 operations. Contract generated from the documentation by API Evangelist (2026-11-06); not the provider''s own document.'
  name: Enrow API
  slug: enrow-io-api
artifact_total: 16
asyncapis:
- description: ''
  name: Enrow Io Webhooks
  slug: enrow-io-webhooks
common:
- group: other
  href: https://artifacts.apis.io/enrow-io/capabilities/enrow-io-capability-edges.yml
  title: Enrow Business Capability Map
  type: CapabilityMap
  url: capabilities/enrow-io-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/enrow-io/rate-limits/enrow-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/enrow-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/enrow-io/plans/enrow-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/enrow-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/enrow-io/rules/enrow-io-rules.yml
  title: ''
  type: Spectral
  url: rules/enrow-io-rules.yml
- group: design
  href: https://artifacts.apis.io/enrow-io/json-ld/enrow-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/enrow-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/enrow-io/vocabulary/enrow-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/enrow-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/enrow-io/asyncapi/enrow-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/enrow-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/enrow-io/data-model/enrow-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/enrow-io-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.enrow.io/
- group: auth
  href: https://artifacts.apis.io/enrow-io/authentication/enrow-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/enrow-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/enrow-io/conformance/enrow-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/enrow-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/enrow-io/llms/enrow-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/enrow-io-llms.txt
- group: other
  href: https://artifacts.apis.io/enrow-io/a2a/enrow-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/enrow-io-a2a.yml
- group: auth
  href: https://artifacts.apis.io/enrow-io/well-known/enrow-io-trust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/enrow-io-trust-security.txt
- group: auth
  href: https://artifacts.apis.io/enrow-io/well-known/enrow-io-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/enrow-io-help-security.txt
- group: agent
  href: https://artifacts.apis.io/enrow-io/well-known/enrow-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/enrow-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/enrow-io/hosts/enrow-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enrow-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/enrow-io/vendors/enrow-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/enrow-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trust.enrow.io/resources/terms
- group: operate
  title: ''
  type: Support
  url: https://help.enrow.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://enrow.io/en/legal/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.enrow.io/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://enrow.io/en/changelog
- group: company
  title: ''
  type: Blog
  url: https://enrow.io/en/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.enrow.io/api-reference/account/info
- group: commercial
  title: ''
  type: Pricing
  url: https://enrow.io/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.enrow.io/da/playbooks/make/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.enrow.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.enrow.io`
- group: auth
  href: https://artifacts.apis.io/enrow-io/security/enrow-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/enrow-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/enrow-io/security/enrow-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enrow-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://enrow.io/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.enrow.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.enrow.io/.well-known/skills/index.json
coverage:
  checked: '2026-11-07'
  detail: Docs are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.enrow.io/api-overview
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-06'
description: Enrow provides a B2B contact data platform that helps sales and marketing teams find verified professional email addresses and direct phone numbers quickly. Their web‑based email finder and verifier works without signup, offering free trials and API access for automated enrichment of CRM records.
image: https://enrow.io/metadata/home/en/opengraph.png
json_schemas:
- name: GetEmailFindBulkResponse
  property_count: 3
  slug: enrow-io-get-email-find-bulk-response
- name: GetEmailFindSingleResponse
  property_count: 4
  slug: enrow-io-get-email-find-single-response
- name: GetPhoneBulkResponse
  property_count: 3
  slug: enrow-io-get-phone-bulk-response
- name: PostEmailVerifySingleResponse
  property_count: 4
  slug: enrow-io-post-email-verify-single-response
- name: PostPhoneBulkResponse
  property_count: 5
  slug: enrow-io-post-phone-bulk-response
- name: PostPhoneSingleResponse
  property_count: 4
  slug: enrow-io-post-phone-single-response
jsonld:
- class_count: 17
  name: Enrow Io Context
  property_count: 20
  slug: enrow-io-context
layout: provider
modified: '2026-11-06'
name: Enrow
nav: Providers
network: true
overview: 'Enrow is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include B2B, Contact Data, Sales Enablement, Email Finder, and Phone Finder.


  The Enrow catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Enrow''s developer surface includes authentication, support, changelog, engineering blog, API reference, pricing, getting-started guide, and 27 more developer resources.'
plans:
- name: Enrow Plans Pricing
  plan_count: 3
  slug: enrow-io-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: Enrow Rate Limits
  slug: enrow-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Enrow API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: enrow-io-rules
score:
  band: developing
  composite: 53.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 51.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.81
  coverage:
    artifact_dirs: 23
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 57.4
    discoverability: 75.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.8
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
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Enrow Authentication
  slug: enrow-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Enrow Domain Security
  slug: enrow-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Enrow Trust Center
  slug: enrow-io-trust-center
  summary_line: ISO 27001, PCI DSS, GDPR
slug: enrow-io
tags:
- B2B
- Contact Data
- Sales Enablement
- Email Finder
- Phone Finder
website: https://enrow.io/
---
