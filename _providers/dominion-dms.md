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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.dominiondms.com/security/
- group: agent
  href: https://artifacts.apis.io/dominion-dms/llms/dominion-dms-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dominion-dms-llms.txt
- group: other
  href: https://artifacts.apis.io/dominion-dms/hosts/dominion-dms-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dominion-dms-hosts.yml
- group: other
  href: https://artifacts.apis.io/dominion-dms/vendors/dominion-dms-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dominion-dms-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.dominiondms.com/security/
- group: start
  title: ''
  type: Login
  url: https://vue.dominiondms.com/vue2/system/login
- group: auth
  href: https://artifacts.apis.io/dominion-dms/security/dominion-dms-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dominion-dms-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/dominion-dms/security/dominion-dms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dominion-dms-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dominiondms.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.dominiondms.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.dominiondms.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.dominiondms.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.dominiondms.com/
- group: operate
  title: ''
  type: Support
  url: https://www.dominiondms.com/client-support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dominiondms.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dominiondms.com/privacy-policy/
coverage:
  checked: '2026-11-16'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite public documentation at help.dominiondms.com.
  evidence:
  - status: 404
    url: https://api.dominiondms.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Dominion DMS provides dealer management software solutions, offering tools for dealership operations, client support, business continuity planning, and integration with OEM partners. Their platform includes VUE DMS, VUE Net, and OverVUE services, focusing on security, continuity, and customer engagement.
layout: provider
modified: '2026-11-16'
name: Dominion DMS
nav: Providers
network: true
overview: 'Dominion DMS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Dealer Management, Software, Automotive, CRM, and Cloud.


  Dominion DMS''s developer surface includes documentation, API reference, getting-started guide, support, and 12 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 22.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.42
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 51.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.4
  provenance:
    mcp: unknown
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
  name: Dominion DMS Domain Security
  slug: dominion-dms-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Dominion DMS Trust Center
  slug: dominion-dms-trust-center
  summary_line: SOC 2, ISO 27001
slug: dominion-dms
tags:
- Dealer Management
- Software
- Automotive
- CRM
- Cloud
website: https://dominiondms.com/
---
