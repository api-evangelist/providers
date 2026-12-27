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
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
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
  score: 16.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Signal House API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: Signal House API
  slug: signalhouse-io-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/signalhouse-io/capabilities/signalhouse-io-capability-edges.yml
  title: Signal House Business Capability Map
  type: CapabilityMap
  url: capabilities/signalhouse-io-capability-edges.yml
- group: operate
  title: ''
  type: Support
  url: https://signalhouse.io/solutions/support
- group: docs
  title: ''
  type: Documentation
  url: https://help.signalhouse.io/
- group: commercial
  href: https://artifacts.apis.io/signalhouse-io/plans/signalhouse-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/signalhouse-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/signalhouse-io/rules/signalhouse-io-rules.yml
  title: ''
  type: Spectral
  url: rules/signalhouse-io-rules.yml
- group: design
  href: https://artifacts.apis.io/signalhouse-io/json-ld/signalhouse-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/signalhouse-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/signalhouse-io/vocabulary/signalhouse-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/signalhouse-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/signalhouse-io/data-model/signalhouse-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/signalhouse-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/signalhouse-io/conformance/signalhouse-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/signalhouse-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/signalhouse-io/llms/signalhouse-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signalhouse-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/signalhouse-io/well-known/signalhouse-io-app2-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/signalhouse-io-app2-security.txt
- group: agent
  href: https://artifacts.apis.io/signalhouse-io/well-known/signalhouse-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/signalhouse-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/signalhouse-io/hosts/signalhouse-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/signalhouse-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/signalhouse-io/vendors/signalhouse-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/signalhouse-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://signalhouse.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://signalhouse.io/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://signalhouse.io/solutions/media
- group: auth
  href: https://artifacts.apis.io/signalhouse-io/security/signalhouse-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signalhouse-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://signalhouse.io
- group: start
  title: ''
  type: GettingStarted
  url: https://signalhouse.io/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://signalhouse.io/pricing
coverage:
  checked: '2026-11-16'
  detail: OpenAPI spec URLs on app2.signalhouse.io return HTML pages instead of JSON/YAML, indicating docs are not machine‑readable.
  evidence:
  - status: 200
    url: https://app2.signalhouse.io/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: Signal House provides A2P SMS, MMS, short code, toll‑free and voice APIs aimed at small‑to‑medium businesses. Their platform offers up to 50% lower pricing than major competitors, with free credit for new accounts, detailed documentation, and tools for 10DLC, compliance, and multi‑channel messaging solutions across industries.
image: https://cdn.prod.website-files.com/6a73bc8ca59882d08d8d593b/6aadb51a7d15443eca81350d_Signal%20House%20(1).png
json_schemas:
- name: PostMessageMmsRequest
  property_count: 1
  slug: signalhouse-io-post-message-mms-request
- name: PostMessageSmsRequest
  property_count: 1
  slug: signalhouse-io-post-message-sms-request
jsonld:
- class_count: 2
  name: Signalhouse Io Context
  property_count: 1
  slug: signalhouse-io-context
layout: provider
modified: '2026-11-16'
name: Signal House
nav: Providers
network: true
overview: 'Signal House is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SMS, MMS, Voice, CPaaS, and 10DLC.


  The Signal House catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Signal House''s developer surface includes support, documentation, getting-started guide, pricing, and 17 more developer resources.'
plans:
- name: Signal House Plans Pricing
  plan_count: 3
  slug: signalhouse-io-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Signal House API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: signalhouse-io-rules
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 20.4
      score: 17.0
      weight: 0.15
    base: 31.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.59
  coverage:
    artifact_dirs: 17
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 21.1
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.6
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
    regime: Telecommunications
    regime_id: telecommunications
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Signal House Domain Security
  slug: signalhouse-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: signalhouse-io
tags:
- SMS
- MMS
- Voice
- CPaaS
- 10DLC
- Messaging APIs
- Voice APIs
- A2P
website: https://signalhouse.io
---
