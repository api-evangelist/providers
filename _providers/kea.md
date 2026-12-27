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
- description: Kea DHCP provides DHCP services; documentation is available at the ISC Knowledge Base.
  name: Kea DHCP API
  slug: kea-dhcp-api
- description: Kea DHCP API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-05); not the provider's own document.
  name: Kea DHCP API
  slug: kea-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/kea/rules/kea-rules.yml
  title: ''
  type: Spectral
  url: rules/kea-rules.yml
- group: design
  href: https://artifacts.apis.io/kea/json-ld/kea-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kea-context.jsonld
- group: design
  href: https://artifacts.apis.io/kea/vocabulary/kea-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kea-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kea/data-model/kea-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kea-data-model.yml
- group: auth
  href: https://artifacts.apis.io/kea/authentication/kea-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kea-authentication.yml
- group: design
  href: https://artifacts.apis.io/kea/conformance/kea-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kea-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kea/llms/kea-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kea-llms.txt
- group: auth
  href: https://artifacts.apis.io/kea/well-known/kea-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kea-security.txt
- group: auth
  href: https://artifacts.apis.io/kea/well-known/kea-isc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kea-isc-security.txt
- group: agent
  href: https://artifacts.apis.io/kea/well-known/kea-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kea-well-known.yml
- group: other
  href: https://artifacts.apis.io/kea/hosts/kea-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kea-hosts.yml
- group: other
  href: https://artifacts.apis.io/kea/vendors/kea-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kea-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.isc.org/terms-and-conditions/
- group: auth
  title: ''
  type: Security
  url: https://www.isc.org/tags/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.isc.org/privacy
- group: start
  title: ''
  type: Login
  url: https://demo.stork.isc.org/login
- group: other
  title: ''
  type: Leadership
  url: https://www.isc.org/team
- group: docs
  title: ''
  type: Documentation
  url: https://kb.isc.org/docs/aa-01615
- group: operate
  title: ''
  type: ChangeLog
  url: https://gitlab.isc.org/isc-projects/kea/-/wikis/Release-Notes
- group: start
  title: ''
  type: GettingStarted
  url: https://kb.isc.org/docs/aa-00768
- group: auth
  href: https://artifacts.apis.io/kea/security/kea-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kea-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kea/security/kea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kea-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.isc.org/kea
coverage:
  checked: '2026-12-05'
  detail: Documentation is available but no OpenAPI/AsyncAPI/GraphQL spec could be found for the Kea DHCP API.
  evidence:
  - status: 200
    url: https://kb.isc.org/docs/aa-01615
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Kea DHCP is an open source DHCPv4 and DHCPv6 server developed by the Internet Systems Consortium (ISC). It runs on Linux, Unix and macOS platforms and is offered as pre‑built packages or source code. The software includes modular daemons, a REST API, and optional hooks, and can use MySQL or PostgreSQL backends for lease and reservation data. ISC provides professional support plans for enterprise deployments.
json_schemas:
- name: PostFooBarRequest
  property_count: 3
  slug: kea-post-foo-bar-request
jsonld:
- class_count: 1
  name: Kea Context
  property_count: 3
  slug: kea-context
layout: provider
modified: '2026-12-04'
name: Kea DHCP
nav: Providers
network: true
overview: 'Kea DHCP is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include DHCP, Open Source, Server Software, REST API, and Database Backend.


  The Kea DHCP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kea DHCP''s developer surface includes authentication, documentation, changelog, getting-started guide, and 19 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Kea DHCP API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: kea-rules
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    base: 29.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.59
  coverage:
    artifact_dirs: 18
    catalog_earned: 46.2
    catalog_earned_first_party: 0.0
    catalog_gap: 68.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 18.4
    developer_ergonomics: 32.6
    discoverability: 73.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.6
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
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kea/kea-2026-12-08T222544.png
security:
- kind: authentication
  name: Kea DHCP Authentication
  slug: kea-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Kea DHCP Domain Security
  slug: kea-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Kea DHCP Vulnerability Disclosure
  slug: kea-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: kea
tags:
- DHCP
- Open Source
- Server Software
- REST API
- Database Backend
- Technical Support
website: https://www.isc.org/kea
---
