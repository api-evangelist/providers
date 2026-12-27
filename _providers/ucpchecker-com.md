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
    agentic_commerce: self
    auth_clarity: bearer
    cli: half
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for UCP Checker providing validation endpoints as documented
  name: UCP Checker API
  slug: ucp-checker-api
- baseURL: https://ucpchecker.com
  baseurl_source: declared
  description: UCP Checker API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: UCP Checker API
  slug: ucpchecker-com-api
artifact_total: 13
asyncapis:
- description: ''
  name: Ucpchecker Com Webhooks
  slug: ucpchecker-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/ucpchecker-com/capabilities/ucpchecker-com-capability-edges.yml
  title: UCP Checker Business Capability Map
  type: CapabilityMap
  url: capabilities/ucpchecker-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/ucpchecker-com/rules/ucpchecker-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ucpchecker-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ucpchecker-com/json-ld/ucpchecker-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ucpchecker-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ucpchecker-com/vocabulary/ucpchecker-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ucpchecker-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ucpchecker-com/asyncapi/ucpchecker-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ucpchecker-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ucpchecker-com/data-model/ucpchecker-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ucpchecker-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/ucpchecker-com/cli/ucpchecker-com-cli.yml
  title: ''
  type: CLI
  url: cli/ucpchecker-com-cli.yml
- group: design
  href: https://artifacts.apis.io/ucpchecker-com/conventions/ucpchecker-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ucpchecker-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/ucpchecker-com/conventions/ucpchecker-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ucpchecker-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ucpchecker-com/authentication/ucpchecker-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ucpchecker-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/ucpchecker-com/conformance/ucpchecker-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ucpchecker-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ucpchecker-com/llms/ucpchecker-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ucpchecker-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ucpchecker-com/well-known/ucpchecker-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ucpchecker-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ucpchecker-com/hosts/ucpchecker-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ucpchecker-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ucpchecker-com/vendors/ucpchecker-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ucpchecker-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/ucpchecker-com/packages/ucpchecker-com-packages.yml
  title: ''
  type: SDKs
  url: packages/ucpchecker-com-packages.yml
- group: build
  href: https://artifacts.apis.io/ucpchecker-com/packages/ucpchecker-com-packages.yml
  title: ''
  type: Packages
  url: packages/ucpchecker-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ucpchecker.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ucpchecker.com/privacy
- group: start
  title: ''
  type: Login
  url: https://ucpchecker.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://ucpchecker.com/docs
- group: company
  title: ''
  type: Blog
  url: https://ucpchecker.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://ucpchecker.com/mcp-tools/get-onboarding-status
- group: auth
  href: https://artifacts.apis.io/ucpchecker-com/security/ucpchecker-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ucpchecker-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ucpchecker.com/
coverage:
  checked: '2026-11-27'
  detail: Documentation is public but no machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract is published.
  evidence:
  - status: 200
    url: https://ucpchecker.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: UCP Checker is an independent platform that validates Universal Commerce Protocol (UCP) profiles against the specification, provides a public directory of checked stores, and offers tools for developers to integrate UCP validation into their agents. It operates as a free service, offering documentation, API endpoints, and developer resources without affiliation to any UCP council or commercial platform.
image: https://ucpchecker.com/og-assets/pages/home.png?v=70c89414
json_schemas:
- name: GetArdAgentsResponse
  property_count: 3
  slug: ucpchecker-com-get-ard-agents-response
- name: GetWellKnownUcpResponse
  property_count: 4
  slug: ucpchecker-com-get-well-known-ucp-response
- name: PostArdExploreRequest
  property_count: 1
  slug: ucpchecker-com-post-ard-explore-request
- name: PostArdExploreResponse
  property_count: 2
  slug: ucpchecker-com-post-ard-explore-response
- name: PostArdSearchRequest
  property_count: 4
  slug: ucpchecker-com-post-ard-search-request
- name: PostArdSearchResponse
  property_count: 3
  slug: ucpchecker-com-post-ard-search-response
jsonld:
- class_count: 12
  name: Ucpchecker Com Context
  property_count: 16
  slug: ucpchecker-com-context
layout: provider
modified: '2026-11-27'
name: UCP Checker
nav: Providers
network: true
overview: 'UCP Checker is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Validation, Commerce, and Open Source.


  The UCP Checker catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  UCP Checker''s developer surface includes CLI, authentication, documentation, engineering blog, getting-started guide, and 20 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: UCP Checker API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 3
  slug: ucpchecker-com-rules
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 33.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.97
  coverage:
    artifact_dirs: 24
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 51.2
    discoverability: 55.4
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.0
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
- kind: authentication
  name: UCP Checker Authentication
  slug: ucpchecker-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: UCP Checker Domain Security
  slug: ucpchecker-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ucpchecker-com
tags:
- Company
- Validation
- Commerce
- Open Source
website: https://ucpchecker.com/
---
