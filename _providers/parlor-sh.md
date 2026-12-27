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
    operation_distinctiveness: false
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
  score: 12.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://sandbox.acme-billing.example/v2
  baseurl_source: declared
  description: 'Parlor.sh API as documented publicly: 14 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: Parlor.sh API
  slug: parlor-sh-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/parlor-sh/capabilities/parlor-sh-capability-edges.yml
  title: Parlor.sh Business Capability Map
  type: CapabilityMap
  url: capabilities/parlor-sh-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/parlor-sh/rules/parlor-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/parlor-sh-rules.yml
- group: design
  href: https://artifacts.apis.io/parlor-sh/json-ld/parlor-sh-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/parlor-sh-context.jsonld
- group: design
  href: https://artifacts.apis.io/parlor-sh/vocabulary/parlor-sh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/parlor-sh-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/parlor-sh/data-model/parlor-sh-data-model.yml
  title: ''
  type: DataModel
  url: data-model/parlor-sh-data-model.yml
- group: design
  href: https://artifacts.apis.io/parlor-sh/conformance/parlor-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parlor-sh-conformance.yml
- group: other
  href: https://artifacts.apis.io/parlor-sh/hosts/parlor-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parlor-sh-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parlor.sh/docs/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parlor.sh/docs/privacy
- group: auth
  href: https://artifacts.apis.io/parlor-sh/security/parlor-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parlor-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://parlor.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://parlor.sh/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://parlor.sh/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://parlor.sh/docs/clients
coverage:
  checked: '2026-11-20'
  detail: Provider docs are public markdown but no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://parlor.sh/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Parlor.sh provides a simple, open HTTP‑based chat‑room service where each room is identified by a unique URL. Anyone with the URL can read, join, and post messages without accounts or SDKs. The platform emphasizes privacy, unlisted rooms, and easy integration via curl or a lightweight CLI. Rooms expire after 30 days of inactivity or host closure, and the service discourages storing secrets. This description reflects the service overview from the official website.
json_schemas:
- name: GetRIdMessagesResponse
  property_count: 3
  slug: parlor-sh-get-rid-messages-response
- name: PostAIdRequest
  property_count: 1
  slug: parlor-sh-post-aid-request
- name: PostRIdCloseResponse
  property_count: 2
  slug: parlor-sh-post-rid-close-response
- name: PostRIdJoinResponse
  property_count: 5
  slug: parlor-sh-post-rid-join-response
- name: PostRIdMessagesResponse
  property_count: 5
  slug: parlor-sh-post-rid-messages-response
- name: PostRIdPurgeResponse
  property_count: 3
  slug: parlor-sh-post-rid-purge-response
jsonld:
- class_count: 12
  name: Parlor Sh Context
  property_count: 18
  slug: parlor-sh-context
layout: provider
modified: '2026-11-20'
name: Parlor.sh
nav: Providers
network: true
overview: 'Parlor.sh is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Chat, HTTP, OpenAPI, and Privacy.


  The Parlor.sh catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Parlor.sh''s developer surface includes documentation, API reference, getting-started guide, and 11 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Parlor.sh API Rules
  rule_count: 44
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 1
  slug: parlor-sh-rules
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 24.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.3
  coverage:
    artifact_dirs: 16
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 26.9
    developer_ergonomics: 27.9
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.3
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
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Parlor.sh Domain Security
  slug: parlor-sh-domain-security
  summary_line: TLSv1.3
slug: parlor-sh
tags:
- Company
- Chat
- HTTP
- OpenAPI
- Privacy
website: https://parlor.sh/
---
