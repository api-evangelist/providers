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
api_count: 1
apis:
- baseURL: https://agcod-v2-gamma.amazon.com
  baseurl_source: declared
  description: 'Amazon Relay API as documented publicly: 16 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: Amazon Relay API
  slug: amazon-relay-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/amazon-relay/capabilities/amazon-relay-capability-edges.yml
  title: Amazon Relay Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-relay-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/amazon-relay/rules/amazon-relay-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-relay-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-relay/json-ld/amazon-relay-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-relay-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-relay/vocabulary/amazon-relay-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-relay-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-relay/data-model/amazon-relay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-relay-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/amazonvrp
- group: design
  href: https://artifacts.apis.io/amazon-relay/conformance/amazon-relay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-relay-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-relay/llms/amazon-relay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-relay-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-relay/well-known/amazon-relay-aws-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-relay-aws-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-relay/well-known/amazon-relay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-relay-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-relay/hosts/amazon-relay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-relay-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-relay/vendors/amazon-relay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-relay-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AmazonAppDev
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: docs
  title: ''
  type: Documentation
  url: https://developer.amazon.com/
- group: auth
  href: https://artifacts.apis.io/amazon-relay/security/amazon-relay-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-relay-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-relay/security/amazon-relay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-relay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://relay.amazon.com/
- group: company
  title: ''
  type: Blog
  url: https://relay.amazon.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://relay.amazon.com/terms
coverage:
  checked: '2026-11-15'
  detail: Documentation pages are HTML with heavy JavaScript and no machine‑readable OpenAPI or other contract files were found.
  evidence:
  - status: 200
    url: https://relay.amazon.com/get-started
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: Amazon Relay is a service that connects trucking companies with Amazon freight opportunities. It provides a free load board, tools for carriers to find, bid on, and manage loads, and offers safety, insurance, and compliance resources. The platform includes mobile apps for iOS and Android, detailed carrier requirements, performance grading, and a blog with industry insights, helping carriers grow their business with Amazon.
image: https://d18279jai9mgjk.cloudfront.net/c7/01/27e978c44595bf32d87c8108f6a8/relay-logo.svg
json_schemas:
- name: PostActivationstatuscheckRequest
  property_count: 4
  slug: amazon-relay-post-activationstatuscheck-request
- name: PostActivationstatuscheckResponse
  property_count: 7
  slug: amazon-relay-post-activationstatuscheck-response
- name: PostDeactivategiftcardRequest
  property_count: 4
  slug: amazon-relay-post-deactivategiftcard-request
- name: PostDeactivategiftcardResponse
  property_count: 7
  slug: amazon-relay-post-deactivategiftcard-response
- name: PostGetgiftcardResponse
  property_count: 9
  slug: amazon-relay-post-getgiftcard-response
- name: PostValidateaccountforamazonbalanceloadResponse
  property_count: 7
  slug: amazon-relay-post-validateaccountforamazonbalanceload-response
jsonld:
- class_count: 10
  name: Amazon Relay Context
  property_count: 25
  slug: amazon-relay-context
layout: provider
modified: '2026-11-15'
name: Amazon Relay
nav: Providers
network: true
overview: 'Amazon Relay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Freight, Transportation, and Carrier.


  The Amazon Relay catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Amazon Relay''s developer surface includes getting-started guide, documentation, engineering blog, and 17 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Amazon Relay API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 2
  slug: amazon-relay-rules
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 20.4
      score: 23.3
      weight: 0.15
    base: 28.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.54
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 23.3
    discoverability: 83.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/amazon-relay/amazon-relay-2026-12-08T192103.png
security:
- kind: domain-security
  name: Amazon Relay Domain Security
  slug: amazon-relay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Relay Vulnerability Disclosure
  slug: amazon-relay-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: amazon-relay
tags:
- Company
- Logistics
- Freight
- Transportation
- Carrier
website: https://relay.amazon.com/
---
