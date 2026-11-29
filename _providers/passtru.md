---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    agent_skills: unknown
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.9
  scored_at: '2026-11-28'
api_count: 1
apis:
- baseURL: https://login.passtru.io
  baseurl_source: declared
  description: 'Passtru API as documented publicly: 21 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: Passtru API
  slug: passtru-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/passtru/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/passtru
- group: design
  href: https://artifacts.apis.io/passtru/rules/passtru-rules.yml
  title: ''
  type: Spectral
  url: rules/passtru-rules.yml
- group: design
  href: https://artifacts.apis.io/passtru/json-ld/passtru-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/passtru-context.jsonld
- group: design
  href: https://artifacts.apis.io/passtru/vocabulary/passtru-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/passtru-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/passtru/data-model/passtru-data-model.yml
  title: ''
  type: DataModel
  url: data-model/passtru-data-model.yml
- group: auth
  href: https://artifacts.apis.io/passtru/authentication/passtru-authentication.yml
  title: ''
  type: Authentication
  url: authentication/passtru-authentication.yml
- group: design
  href: https://artifacts.apis.io/passtru/conformance/passtru-conformance.yml
  title: ''
  type: Conformance
  url: conformance/passtru-conformance.yml
- group: agent
  href: https://artifacts.apis.io/passtru/well-known/passtru-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/passtru-well-known.yml
- group: build
  href: https://artifacts.apis.io/passtru/packages/passtru-packages.yml
  title: ''
  type: SDKs
  url: packages/passtru-packages.yml
- group: build
  href: https://artifacts.apis.io/passtru/packages/passtru-packages.yml
  title: ''
  type: Packages
  url: packages/passtru-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.passtru.io/status/status
- group: agent
  href: https://artifacts.apis.io/passtru/llms/passtru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/passtru-llms.txt
- group: other
  href: https://artifacts.apis.io/passtru/hosts/passtru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/passtru-hosts.yml
- group: other
  href: https://artifacts.apis.io/passtru/vendors/passtru-vendors.yml
  title: ''
  type: Vendors
  url: vendors/passtru-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://passtru.io/en/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://passtru.io/en/legal/terms
- group: start
  title: ''
  type: Login
  url: https://passtru.io/en/auth/login
- group: start
  title: ''
  type: GettingStarted
  url: https://passtru.io/en/developers/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://passtru.io/en/developers
- group: auth
  href: https://artifacts.apis.io/passtru/security/passtru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/passtru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://passtru.io
- group: docs
  title: ''
  type: Documentation
  url: https://passtru.io/en/developers
- group: company
  title: ''
  type: Blog
  url: https://passtru.io/en/resources
- group: other
  href: https://artifacts.apis.io/passtru/privacy/passtru-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/passtru-privacy-policy.yml
coverage:
  checked: '2026-11-11'
  detail: Developer portal https://passtru.io/en/developers returns HTML with no OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://passtru.io/en/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-21'
description: Passtru provides identity verification services that enable users to prove who they are once and share only the necessary proof with services. It supports age verification, KYC, document verification, and sanctions screening through standard OIDC flows, public APIs, SDK helpers, signed webhooks, and receipt-aware verification flows. The platform offers developer documentation, integration guides, and resources for businesses and agents to implement secure identity proofing.
image: https://passtru.io/og-image.png
json_schemas:
- name: GetOauthV2KeysResponse
  property_count: 1
  slug: passtru-get-oauth-v2-keys-response
- name: GetOidcV1UserinfoResponse
  property_count: 5
  slug: passtru-get-oidc-v1-userinfo-response
- name: GetWellKnownOpenidConfigurationResponse
  property_count: 13
  slug: passtru-get-well-known-openid-configuration-response
- name: PostApiV1PublicAppsApp123SessionsRequest
  property_count: 7
  slug: passtru-post-api-v1-public-apps-app123-sessions-request
- name: PostOauthV2RevokeResponse
  property_count: 1
  slug: passtru-post-oauth-v2-revoke-response
- name: PostOauthV2TokenResponse
  property_count: 5
  slug: passtru-post-oauth-v2-token-response
jsonld:
- class_count: 8
  name: Passtru Context
  property_count: 32
  slug: passtru-context
layout: provider
modified: '2026-10-21'
name: Passtru
nav: Providers
network: true
overview: 'Passtru is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Identity Verification, Age Verification, KYC, Document Verification, and Sanctions Screening.


  The Passtru catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Passtru''s developer surface includes authentication, getting-started guide, API reference, documentation, engineering blog, and 20 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Passtru API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: passtru-rules
score:
  band: developing
  composite: 39.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    base: 38.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.47
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 56.4
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 39.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/passtru/passtru-2026-11-03T140948.png
security:
- kind: authentication
  name: Passtru Authentication
  slug: passtru-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Passtru Domain Security
  slug: passtru-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: identity-verification
  slug: passtru-identity-verification
slug: passtru
tags:
- Identity Verification
- Age Verification
- KYC
- Document Verification
- Sanctions Screening
website: https://passtru.io
---
