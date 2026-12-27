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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: RxVantage API documentation
  name: RxVantage API
  slug: rxvantage-api-2
- baseURL: https://rest-api-sandbox.rxvantage.com
  baseurl_source: declared
  description: RxVantage API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-19); not the provider's own document.
  name: RxVantage API
  slug: rxvantage-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/rxvantage/well-known/rxvantage-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rxvantage-well-known.yml
- group: design
  href: https://artifacts.apis.io/rxvantage/rules/rxvantage-rules.yml
  title: ''
  type: Spectral
  url: rules/rxvantage-rules.yml
- group: design
  href: https://artifacts.apis.io/rxvantage/json-ld/rxvantage-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rxvantage-context.jsonld
- group: design
  href: https://artifacts.apis.io/rxvantage/vocabulary/rxvantage-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rxvantage-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rxvantage/data-model/rxvantage-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rxvantage-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.rxvantage.com/
- group: auth
  href: https://artifacts.apis.io/rxvantage/authentication/rxvantage-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rxvantage-authentication.yml
- group: design
  href: https://artifacts.apis.io/rxvantage/conformance/rxvantage-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rxvantage-conformance.yml
- group: other
  href: https://artifacts.apis.io/rxvantage/hosts/rxvantage-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rxvantage-hosts.yml
- group: other
  href: https://artifacts.apis.io/rxvantage/vendors/rxvantage-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rxvantage-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://rxvantage-docs.netlify.app/docs/getting-started/summary
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.rxvantage.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rxvantage
- group: auth
  href: https://artifacts.apis.io/rxvantage/security/rxvantage-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rxvantage-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/rxvantage/security/rxvantage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rxvantage-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rxvantage.com/
coverage:
  checked: '2026-12-19'
  detail: Main site renders a JavaScript shell and no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://www.rxvantage.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: RxVantage provides a modern platform connecting healthcare providers with life science companies, offering tools for education, virtual meetings, and resource sharing. Their solution enables providers to access up‑to‑date medical information, schedule appointments, and engage with industry representatives through a secure, user‑friendly application. RxVantage aims to streamline communication and improve patient care by bridging the gap between clinical practice and pharmaceutical expertise.
json_schemas:
- name: PostAuthRefreshTokenResponse
  property_count: 2
  slug: rxvantage-post-auth-refresh-token-response
- name: PostAuthenticateappResponse
  property_count: 3
  slug: rxvantage-post-authenticateapp-response
- name: PostV1UserMessagesSendResponse
  property_count: 6
  slug: rxvantage-post-v1-user-messages-send-response
jsonld:
- class_count: 3
  name: Rxvantage Context
  property_count: 1
  slug: rxvantage-context
layout: provider
modified: '2026-12-18'
name: RxVantage
nav: Providers
network: true
overview: 'RxVantage is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Education, Virtual Meetings, Life Sciences, and Platform.


  The RxVantage catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RxVantage''s developer surface includes authentication, getting-started guide, documentation, and 13 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: RxVantage API Rules
  rule_count: 41
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 2
  slug: rxvantage-rules
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 12.1
      score: 14.6
      weight: 0.15
    base: 23.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.05
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.8
    catalog_earned_first_party: 0.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 32.6
    discoverability: 53.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: RxVantage Authentication
  slug: rxvantage-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: RxVantage Domain Security
  slug: rxvantage-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: RxVantage Trust Center
  slug: rxvantage-trust-center
  summary_line: SOC 2
slug: rxvantage
tags:
- Healthcare
- Education
- Virtual Meetings
- Life Sciences
- Platform
website: https://www.rxvantage.com/
---
