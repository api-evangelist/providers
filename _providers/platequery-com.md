---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: PlateQuery provides vehicle registration data APIs.
  name: PlateQuery API
  slug: platequery-api
- description: 'PlateQuery API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: PlateQuery API
  slug: platequery-com-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/platequery-com/rules/platequery-com-rules.yml
  title: ''
  type: Spectral
  url: rules/platequery-com-rules.yml
- group: design
  href: https://artifacts.apis.io/platequery-com/vocabulary/platequery-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/platequery-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/platequery-com/conformance/platequery-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/platequery-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/platequery-com/llms/platequery-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/platequery-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/platequery-com/well-known/platequery-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/platequery-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/platequery-com/hosts/platequery-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/platequery-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/platequery-com/vendors/platequery-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/platequery-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://platequery.com/signup/
- group: auth
  href: https://artifacts.apis.io/platequery-com/security/platequery-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/platequery-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://platequery.com/
- group: docs
  title: ''
  type: Documentation
  url: https://platequery.com/about
- group: docs
  title: ''
  type: APIReference
  url: https://api.platequery.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://platequery.com/pages/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://platequery.com/pages/terms-of-service/
- group: operate
  title: ''
  type: Contact
  url: https://platequery.com/contact
- group: company
  title: ''
  type: Blog
  url: https://platequery.com/pages/
- group: commercial
  title: ''
  type: Pricing
  url: https://platequery.com/business
coverage:
  checked: '2026-11-21'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing known API hosts.
  evidence:
  - status: 404
    url: https://api.platequery.com/openapi.json
  - status: 404
    url: https://api.platequery.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: PlateQuery provides a privacy‑first service that lets anyone leave a message for a vehicle owner in the United States using only the license plate. The platform covers all 50 states and Washington, DC, offering read‑only API access to public plate messages and ALPR lookup history. It aims to help neighbors resolve minor issues, improve plate‑related transparency, and protect both sender and owner privacy without sharing personal data.
image: https://platequery.com/static/images/og/platequery-share.png
layout: provider
modified: '2026-11-21'
name: PlateQuery
nav: Providers
network: true
overview: 'PlateQuery is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Vehicles, Privacy, Messaging, and Community.


  The PlateQuery catalog on APIs.io includes 1 Spectral governance ruleset.


  PlateQuery''s developer surface includes signup flow, documentation, API reference, engineering blog, pricing, and 12 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: PlateQuery API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: platequery-com-rules
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 22.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.68
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.8
    catalog_earned_first_party: 0.0
    catalog_gap: 82.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 12.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.7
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PlateQuery Domain Security
  slug: platequery-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: platequery-com
tags:
- Vehicles
- Privacy
- Messaging
- Community
website: https://platequery.com/
---
