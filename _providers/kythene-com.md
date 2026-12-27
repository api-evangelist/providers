---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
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
  score: 33.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Kythene provides an AI-native collaboration platform. API documentation is available at the Docs site but no machine‑readable contract was found.
  name: Kythene API
  slug: kythene-api
- description: 'Kythene API as documented publicly: 11 operations. Contract generated from the documentation by API Evangelist (2026-11-14); not the provider''s own document.'
  name: Kythene API
  slug: kythene-com-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/kythene-com/capabilities/kythene-com-capability-edges.yml
  title: Kythene Business Capability Map
  type: CapabilityMap
  url: capabilities/kythene-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/kythene-com/plans/kythene-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kythene-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kythene-com/rules/kythene-com-rules.yml
  title: ''
  type: Spectral
  url: rules/kythene-com-rules.yml
- group: design
  href: https://artifacts.apis.io/kythene-com/json-ld/kythene-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kythene-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/kythene-com/vocabulary/kythene-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kythene-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kythene-com/data-model/kythene-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kythene-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/kythene-com/cli/kythene-com-cli.yml
  title: ''
  type: CLI
  url: cli/kythene-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/kythene-com/security/kythene-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/kythene-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kythene-com/authentication/kythene-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kythene-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/kythene-com/conformance/kythene-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kythene-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kythene-com/llms/kythene-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kythene-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/kythene-com/well-known/kythene-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kythene-com-security.txt
- group: auth
  href: https://artifacts.apis.io/kythene-com/well-known/kythene-com-kythene-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kythene-com-kythene-security.txt
- group: agent
  href: https://artifacts.apis.io/kythene-com/well-known/kythene-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kythene-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kythene-com/hosts/kythene-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kythene-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kythene-com/vendors/kythene-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kythene-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kythene.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kythene.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kythene.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://www.kythene.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.kythene.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/kythene-com/security/kythene-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kythene-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kythene-com/security/kythene-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kythene-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kythene.com/
coverage:
  checked: '2026-11-14'
  detail: Documentation pages are public but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract could be located.
  evidence:
  - status: 200
    url: https://www.kythene.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-14'
description: Kythene provides an all-in-one platform for AI-native teams, offering shared and reviewed workspaces, memory, wiki, facts and decisions, asks, toolkits, and integrations over MCP, available both hosted and self‑hosted. It aims to streamline collaboration and knowledge management for AI‑driven projects.
image: https://www.kythene.com/og-image.png?v=v0.85.0
json_schemas:
- name: PostV2AllowbucketkeyRequest
  property_count: 3
  slug: kythene-com-post-v2-allowbucketkey-request
- name: PostV2ApplyclusterlayoutRequest
  property_count: 1
  slug: kythene-com-post-v2-applyclusterlayout-request
- name: PostV2CreatebucketRequest
  property_count: 1
  slug: kythene-com-post-v2-createbucket-request
- name: PostV2ImportkeyRequest
  property_count: 3
  slug: kythene-com-post-v2-importkey-request
- name: PostV2UpdateclusterlayoutRequest
  property_count: 1
  slug: kythene-com-post-v2-updateclusterlayout-request
- name: PutApiProvisioningV1WorkspacesIdRequest
  property_count: 4
  slug: kythene-com-put-api-provisioning-v1-workspaces-id-request
jsonld:
- class_count: 6
  name: Kythene Com Context
  property_count: 11
  slug: kythene-com-context
layout: provider
modified: '2026-11-14'
name: Kythene
nav: Providers
network: true
overview: 'Kythene is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Collaboration, Knowledge Management, and Platform.


  The Kythene catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kythene''s developer surface includes CLI, authentication, pricing, documentation, getting-started guide, and 19 more developer resources.'
plans:
- name: Kythene Plans Pricing
  plan_count: 6
  slug: kythene-com-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Kythene API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: kythene-com-rules
score:
  band: thin
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 36.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.03
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 39.0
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
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kythene-com/kythene-com-2026-12-08T223724.png
security:
- kind: authentication
  name: Kythene Authentication
  slug: kythene-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Kythene Domain Security
  slug: kythene-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kythene Vulnerability Disclosure
  slug: kythene-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: kythene-com
tags:
- Company
- Artificial Intelligence
- Collaboration
- Knowledge Management
- Platform
website: https://kythene.com/
---
