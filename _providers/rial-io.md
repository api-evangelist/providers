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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Rial Agentic Access
  operation_count: 24
  slug: rial-io-agentic-access
  summary_line: 24 operations · 15 acting
api_count: 1
apis:
- baseURL: https://api.rial.io
  baseurl_source: declared
  description: Check a photo you already have. `POST /v1/audits/sync` answers AI detection in the same call; every other audit is a verification in `audit` mode.
  name: Rial Audits API
  slug: rial-io-audits-api
- baseURL: https://api.rial.io
  baseurl_source: declared
  description: Prepaid photo credits at US$0.20 a photo, bought in packs by an agent with the card a person saved, under a monthly spend cap. Through the API every feature is on in any plan; credits pay for the phot
  name: Rial Credits API
  slug: rial-io-credits-api
- baseURL: https://api.rial.io
  baseurl_source: declared
  description: Create, update, inspect and synchronize tenant-scoped databases used by reusable verification templates. Callable with a dashboard session or secret API key.
  name: Rial Databases API
  slug: rial-io-databases-api
- baseURL: https://api.rial.io
  baseurl_source: declared
  description: Publish, update, revoke and inspect link templates — the reusable capture links behind `/l/{token}` (a compact JWT carrying the org and template slugs; the legacy `/l/{org}/{slug}` keeps resolving). C
  name: Rial Templates API
  slug: rial-io-templates-api
- baseURL: https://api.rial.io
  baseurl_source: declared
  description: Create, fetch, list, and finalize verifications. The core of the API — every tenant integration starts here.
  name: Rial Verifications API
  slug: rial-io-verifications-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/rial-io/capabilities/rial-io-capability-edges.yml
  title: Rial Business Capability Map
  type: CapabilityMap
  url: capabilities/rial-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rial-io/agentic-access/rial-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rial-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/rial-io/rules/rial-io-rules.yml
  title: ''
  type: Spectral
  url: rules/rial-io-rules.yml
- group: design
  href: https://artifacts.apis.io/rial-io/json-ld/rial-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rial-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/rial-io/vocabulary/rial-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rial-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rial-io/data-model/rial-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rial-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/rial-io/cli/rial-io-cli.yml
  title: ''
  type: CLI
  url: cli/rial-io-cli.yml
- group: design
  href: https://artifacts.apis.io/rial-io/conventions/rial-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/rial-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/rial-io/conventions/rial-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rial-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/rial-io/authentication/rial-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rial-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/rial-io/errors/rial-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rial-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rial-io/conformance/rial-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rial-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rial-io/llms/rial-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rial-io-llms.txt
- group: other
  href: https://artifacts.apis.io/rial-io/a2a/rial-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rial-io-a2a.yml
- group: auth
  href: https://artifacts.apis.io/rial-io/well-known/rial-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rial-io-app-security.txt
- group: agent
  href: https://artifacts.apis.io/rial-io/well-known/rial-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rial-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/rial-io/hosts/rial-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rial-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/rial-io/vendors/rial-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rial-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/rial-io/packages/rial-io-packages.yml
  title: ''
  type: SDKs
  url: packages/rial-io-packages.yml
- group: build
  href: https://artifacts.apis.io/rial-io/packages/rial-io-packages.yml
  title: ''
  type: Packages
  url: packages/rial-io-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.rial.io/
- group: auth
  href: https://artifacts.apis.io/rial-io/security/rial-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rial-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rial.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rial.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.rial.io/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.rial.io/quickstart.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rial.io/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rial.io
created: '2026-11-23'
description: Rial provides a photo verification platform that authenticates images at the moment of capture. It offers APIs, SDKs, and a CLI for businesses to verify photos, detect AI‑generated images, and manage credit balances. The service includes sandbox testing, detailed error handling, and tools for integrating verification into web, mobile, and AI agent workflows.
image: https://cdn.sanity.io/images/820sjffd/production/b67754aca2fe67bb6e8812435113038da6562018-3600x1890.jpg
json_schemas:
- name: AuditVerification
  property_count: 17
  slug: rial-io-audit-verification
- name: CreateVerificationRequest
  property_count: 20
  slug: rial-io-create-verification-request
- name: Credits
  property_count: 9
  slug: rial-io-credits
- name: DeveloperVerification
  property_count: 17
  slug: rial-io-developer-verification
- name: LinkTemplate
  property_count: 30
  slug: rial-io-link-template
- name: OperatorDatabase
  property_count: 0
  slug: rial-io-operator-database
jsonld:
- class_count: 12
  name: Rial Io Context
  property_count: 76
  slug: rial-io-context
layout: provider
modified: '2026-11-23'
name: Rial
nav: Providers
network: true
overview: 'Rial publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Audits API, Credits API, Databases API, and 2 more. Tagged areas include Photo Verification, SDK, AI Detection, Security, and Company.


  The Rial catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rial''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, and 23 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Rial API Rules
  rule_count: 64
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 10
  slug: rial-io-rules
score:
  band: developing
  composite: 47.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.57
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 77.6
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Rial Authentication
  slug: rial-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Rial Domain Security
  slug: rial-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rial-io
tags:
- Photo Verification
- SDK
- AI Detection
- Security
- Company
website: https://rial.io/
---
