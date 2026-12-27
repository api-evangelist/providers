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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 34.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for KestrelVoice platform providing call logs, appointments, analytics and webhooks.
  name: KestrelVoice API
  slug: api
- description: 'KestrelVoice API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: KestrelVoice API
  slug: kestrelvoice-com-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/kestrelvoice-com/plans/kestrelvoice-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kestrelvoice-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kestrelvoice-com/rules/kestrelvoice-com-rules.yml
  title: ''
  type: Spectral
  url: rules/kestrelvoice-com-rules.yml
- group: design
  href: https://artifacts.apis.io/kestrelvoice-com/json-ld/kestrelvoice-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kestrelvoice-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/kestrelvoice-com/vocabulary/kestrelvoice-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kestrelvoice-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kestrelvoice-com/data-model/kestrelvoice-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kestrelvoice-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://kestrelvoice.com/security
- group: design
  href: https://artifacts.apis.io/kestrelvoice-com/conformance/kestrelvoice-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kestrelvoice-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kestrelvoice-com/llms/kestrelvoice-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kestrelvoice-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/kestrelvoice-com/well-known/kestrelvoice-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kestrelvoice-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kestrelvoice-com/hosts/kestrelvoice-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kestrelvoice-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kestrelvoice-com/vendors/kestrelvoice-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kestrelvoice-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://kestrelvoice.com/security
- group: start
  title: ''
  type: Login
  url: https://kestrelvoice.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://kestrelvoice.com/changelog
- group: auth
  href: https://artifacts.apis.io/kestrelvoice-com/security/kestrelvoice-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kestrelvoice-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kestrelvoice-com/security/kestrelvoice-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kestrelvoice-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kestrelvoice-com/security/kestrelvoice-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kestrelvoice-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kestrelvoice.com/
- group: docs
  title: ''
  type: Documentation
  url: https://kestrelvoice.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://kestrelvoice.com/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://kestrelvoice.com/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://kestrelvoice.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://kestrelvoice.com/blog
- group: operate
  title: ''
  type: Support
  url: https://kestrelvoice.com/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kestrelvoice.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kestrelvoice.com/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://kestrelvoice.com/api/mcp
  - status: 200
    url: https://kestrelvoice.com/
  reason: partner-login
  state: gated
created: '2026-11-13'
description: KestrelVoice provides an AI Voice Agent Platform designed for service businesses, enabling AI-driven receptionists, profile cards, and voice interactions. The platform integrates with calendars, CRM systems, websites, and telephony, offering tools like AI call assistants, personal assistants, and workflow automation. It targets industries such as restaurants, healthcare, real estate, and legal services, emphasizing data security and customizable integrations.
image: https://kestrelvoice.com/website-logo-wide.png
json_schemas:
- name: GetApiCallLogsResponse
  property_count: 2
  slug: kestrelvoice-com-get-api-call-logs-response
jsonld:
- class_count: 1
  name: Kestrelvoice Com Context
  property_count: 2
  slug: kestrelvoice-com-context
layout: provider
modified: '2026-11-13'
name: KestrelVoice
nav: Providers
network: true
overview: 'KestrelVoice is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Voice, Platform, Service Businesses, and Integration.


  The KestrelVoice catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  KestrelVoice''s developer surface includes changelog, documentation, API reference, getting-started guide, pricing, engineering blog, support, and 19 more developer resources.'
plans:
- name: KestrelVoice Plans Pricing
  plan_count: 4
  slug: kestrelvoice-com-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: KestrelVoice API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: kestrelvoice-com-rules
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 38.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.34
  coverage:
    artifact_dirs: 20
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 18.4
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.3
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
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kestrelvoice-com/kestrelvoice-com-2026-12-08T222643.png
security:
- kind: domain-security
  name: KestrelVoice Domain Security
  slug: kestrelvoice-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: KestrelVoice Vulnerability Disclosure
  slug: kestrelvoice-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: KestrelVoice Trust Center
  slug: kestrelvoice-com-trust-center
  summary_line: HIPAA, GDPR
slug: kestrelvoice-com
tags:
- Artificial Intelligence
- Voice
- Platform
- Service Businesses
- Integration
website: https://kestrelvoice.com/
---
