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
- description: API documented at InterMIND help center, but no machine‑readable contract was discovered.
  name: InterMIND API
  slug: intermind-api
- description: 'InterMIND API as documented publicly: 14 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: InterMIND API
  slug: intermind-com-api
artifact_total: 16
asyncapis:
- description: ''
  name: Intermind Com Webhooks
  slug: intermind-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/intermind-com/plans/intermind-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/intermind-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/intermind-com/rules/intermind-com-rules.yml
  title: ''
  type: Spectral
  url: rules/intermind-com-rules.yml
- group: design
  href: https://artifacts.apis.io/intermind-com/json-ld/intermind-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/intermind-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/intermind-com/vocabulary/intermind-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/intermind-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/intermind-com/asyncapi/intermind-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/intermind-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/intermind-com/data-model/intermind-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/intermind-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/intermind-com/changelog/intermind-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/intermind-com-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://intermind.com/trust
- group: auth
  href: https://artifacts.apis.io/intermind-com/authentication/intermind-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/intermind-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/intermind-com/conformance/intermind-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/intermind-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/intermind-com/llms/intermind-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/intermind-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/intermind-com/well-known/intermind-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/intermind-com-security.txt
- group: agent
  href: https://artifacts.apis.io/intermind-com/well-known/intermind-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/intermind-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/intermind-com/hosts/intermind-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/intermind-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/intermind-com/vendors/intermind-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/intermind-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://intermind.com/terms
- group: auth
  title: ''
  type: Security
  url: https://intermind.com/features/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://intermind.com/privacy
- group: other
  title: ''
  type: Leadership
  url: https://intermind.com/team
- group: operate
  title: ''
  type: ChangeLog
  url: https://intermind.com/changelog
- group: auth
  href: https://artifacts.apis.io/intermind-com/security/intermind-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/intermind-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/intermind-com/security/intermind-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/intermind-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/intermind-com/security/intermind-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intermind-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://intermind.com/
- group: docs
  title: ''
  type: Documentation
  url: https://intermind.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://intermind.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://intermind.com/blog
- group: operate
  title: ''
  type: Support
  url: https://intermind.com/contacts
coverage:
  checked: '2026-11-12'
  detail: Docs are served as a JavaScript single-page app with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://intermind.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: InterMIND is a self‑funded, distributed team building a multilingual collaboration platform that captures meetings, chats, files and recaps in each participant’s native language. The service provides real‑time translation, document translation, and searchable history, aiming to make every conversation accessible in the language users think in. InterMIND’s mission is to enable smarter collaboration across languages, with features like simultaneous interpretation, multilingual chat, and AI‑driven summaries, serving teams worldwide.
image: https://intermind.com/brand/og-card.png
json_schemas:
- name: GetOauthRegisterResponse
  property_count: 2
  slug: intermind-com-get-oauth-register-response
- name: PostChannelsIdMessagesRequest
  property_count: 1
  slug: intermind-com-post-channels-id-messages-request
- name: PostChannelsIdMessagesResponse
  property_count: 3
  slug: intermind-com-post-channels-id-messages-response
- name: PostMeetingsResponse
  property_count: 8
  slug: intermind-com-post-meetings-response
- name: PostWebhooksRequest
  property_count: 2
  slug: intermind-com-post-webhooks-request
- name: PostWebhooksResponse
  property_count: 5
  slug: intermind-com-post-webhooks-response
jsonld:
- class_count: 8
  name: Intermind Com Context
  property_count: 17
  slug: intermind-com-context
layout: provider
modified: '2026-11-12'
name: InterMIND
nav: Providers
network: true
overview: 'InterMIND is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Collaboration, Multilingual, Artificial Intelligence, Real-Time Translation, and Distributed-team.


  The InterMIND catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  InterMIND''s developer surface includes changelog, authentication, documentation, pricing, engineering blog, support, and 22 more developer resources.'
plans:
- name: InterMIND Plans Pricing
  plan_count: 4
  slug: intermind-com-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: InterMIND API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: intermind-com-rules
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.02
      facet: regulatory
      mean: 15.1
      score: 35.2
      weight: 0.15
    base: 41.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.26
  coverage:
    artifact_dirs: 24
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 27.9
    discoverability: 76.8
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.3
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
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intermind-com/intermind-com-2026-12-08T220946.png
security:
- kind: authentication
  name: InterMIND Authentication
  slug: intermind-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: InterMIND Domain Security
  slug: intermind-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: InterMIND Vulnerability Disclosure
  slug: intermind-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: InterMIND Trust Center
  slug: intermind-com-trust-center
  summary_line: CSA STAR
slug: intermind-com
tags:
- Collaboration
- Multilingual
- Artificial Intelligence
- Real-Time Translation
- Distributed-team
website: https://intermind.com/
---
