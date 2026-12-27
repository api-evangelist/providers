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
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Ockam API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-17); not the provider's own document.
  name: Ockam API
  slug: ockam-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/ockam/rules/ockam-rules.yml
  title: ''
  type: Spectral
  url: rules/ockam-rules.yml
- group: design
  href: https://artifacts.apis.io/ockam/json-ld/ockam-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ockam-context.jsonld
- group: design
  href: https://artifacts.apis.io/ockam/vocabulary/ockam-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ockam-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ockam/data-model/ockam-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ockam-data-model.yml
- group: design
  href: https://artifacts.apis.io/ockam/conformance/ockam-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ockam-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ockam/llms/ockam-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ockam-llms.txt
- group: agent
  href: https://artifacts.apis.io/ockam/well-known/ockam-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ockam-well-known.yml
- group: other
  href: https://artifacts.apis.io/ockam/hosts/ockam-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ockam-hosts.yml
- group: other
  href: https://artifacts.apis.io/ockam/vendors/ockam-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ockam-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ockam/security/ockam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ockam-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ockam.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ockam.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ockam.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.ockam.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/build-trust/ockam
coverage:
  checked: '2026-12-17'
  detail: Documentation is publicly available but provides no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://docs.ockam.io
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Ockam provides a developer-friendly platform for building end‑to‑end encrypted, mutually authenticated connections between applications, devices, and services. By abstracting cryptographic primitives into easy‑to‑use libraries and command‑line tools, Ockam enables secure channels over any transport, including TCP, UDP, Bluetooth, and Kafka, without exposing endpoints to the public Internet. The platform supports multiple languages, offers a zero‑trust architecture, and integrates with existing cloud and on‑premise environments, helping teams implement zero‑trust networking and data protection across complex, multi‑cloud deployments.
image: https://docs.ockam.io/~gitbook/image?url=https%3A%2F%2F380318166-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FB6iKP7pf6tEttefAJJtl%252Fsocialpreview%252FsobydCQGU9AyiHz3IAEq%252Fockam.png%3Falt%3Dmedia%26token%3Df98f8961-18b2-4d1d-8c9e-700a0361b279&width=1200&height=630&sign=29b3a0d649b7b3797bb49ba17d817b1b&sv=3
json_schemas:
- name: GetIndexMdResponse
  property_count: 3
  slug: ockam-get-index-md-response
jsonld:
- class_count: 1
  name: Ockam Context
  property_count: 3
  slug: ockam-context
layout: provider
modified: '2026-12-17'
name: Ockam
nav: Providers
network: true
overview: 'Ockam is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Encryption, Zero Trust, and Developer Tools.


  The Ockam catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ockam''s developer surface includes documentation, API reference, and 13 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Ockam API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: ockam-rules
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 15.1
      score: 6.0
      weight: 0.15
    base: 19.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.05
  coverage:
    artifact_dirs: 16
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 18.4
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.0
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
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ockam Domain Security
  slug: ockam-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ockam
tags:
- Company
- Security
- Encryption
- Zero Trust
- Developer Tools
website: https://www.ockam.io
---
