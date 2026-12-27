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
    operation_distinctiveness: na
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
  score: 32.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for Stackbilder platform, listed without a published machine-readable contract.
  name: Stackbilder API
  slug: stackbilder-api
- baseURL: https://stackbilder.com
  baseurl_source: declared
  description: 'Stackbilt LLC API as documented publicly: 60 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: Stackbilt LLC API
  slug: stackbilder-com-api
artifact_total: 15
common:
- group: auth
  title: ''
  type: Security
  url: https://github.com/Stackbilt-dev/stackbilt_llc/blob/main/docs/legal/cross-repo-security-policy.md
- group: commercial
  href: https://artifacts.apis.io/stackbilder-com/plans/stackbilder-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stackbilder-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stackbilder-com/rules/stackbilder-com-rules.yml
  title: ''
  type: Spectral
  url: rules/stackbilder-com-rules.yml
- group: design
  href: https://artifacts.apis.io/stackbilder-com/json-ld/stackbilder-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stackbilder-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/stackbilder-com/vocabulary/stackbilder-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stackbilder-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/stackbilder-com/data-model/stackbilder-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stackbilder-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/stackbilder-com/cli/stackbilder-com-cli.yml
  title: ''
  type: CLI
  url: cli/stackbilder-com-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.stackbilder.com/
- group: auth
  href: https://artifacts.apis.io/stackbilder-com/authentication/stackbilder-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stackbilder-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/stackbilder-com/conformance/stackbilder-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stackbilder-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stackbilder-com/llms/stackbilder-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stackbilder-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/stackbilder-com/well-known/stackbilder-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stackbilder-com-security.txt
- group: agent
  href: https://artifacts.apis.io/stackbilder-com/well-known/stackbilder-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stackbilder-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/stackbilder-com/hosts/stackbilder-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stackbilder-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/stackbilder-com/vendors/stackbilder-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stackbilder-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/stackbilder-com/packages/stackbilder-com-packages.yml
  title: ''
  type: SDKs
  url: packages/stackbilder-com-packages.yml
- group: build
  href: https://artifacts.apis.io/stackbilder-com/packages/stackbilder-com-packages.yml
  title: ''
  type: Packages
  url: packages/stackbilder-com-packages.yml
- group: start
  title: ''
  type: Login
  url: https://stackbilder.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.stackbilder.com/getting-started/
- group: auth
  href: https://artifacts.apis.io/stackbilder-com/security/stackbilder-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/stackbilder-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/stackbilder-com/security/stackbilder-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stackbilder-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stackbilder-com/security/stackbilder-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stackbilder-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stackbilder.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stackbilder.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.stackbilder.com/api-reference
- group: company
  title: ''
  type: Blog
  url: https://blog.stackbilder.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://stackbilder.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stackbilder.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stackbilder.com/privacy
coverage:
  checked: '2026-11-25'
  detail: API reference page is a JavaScript‑rendered SPA, preventing automated retrieval of a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.stackbilder.com/api-reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-25'
description: Stackbilt LLC, based in San Antonio, Texas, provides a platform and control layer for AI‑built and AI‑operated software. Their Stackbilder platform offers production risk review, hardening services, and a suite of tools such as img‑forge, AI‑app hardening, and various generators to help developers secure and deploy AI applications safely and compliantly.
image: https://stackbilder.com/og-image.png
json_schemas:
- name: GetApiAgentsRoleMemoryResponse
  property_count: 7
  slug: stackbilder-com-get-api-agents-role-memory-response
- name: GetApiFlowsIdResponse
  property_count: 12
  slug: stackbilder-com-get-api-flows-id-response
- name: PostApiAgentsCisoIntakeRequest
  property_count: 9
  slug: stackbilder-com-post-api-agents-ciso-intake-request
- name: PostApiTrustBundleHashSlugRequest
  property_count: 5
  slug: stackbilder-com-post-api-trust-bundle-hash-slug-request
- name: PostApiV1EvidenceAttestResponse
  property_count: 13
  slug: stackbilder-com-post-api-v1-evidence-attest-response
- name: PostApiV1EvidenceLibraryRequest
  property_count: 10
  slug: stackbilder-com-post-api-v1-evidence-library-request
jsonld:
- class_count: 70
  name: Stackbilder Com Context
  property_count: 176
  slug: stackbilder-com-context
layout: provider
modified: '2026-11-25'
name: Stackbilt LLC
nav: Providers
network: true
overview: 'Stackbilt LLC is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Security, Platform, Production, and Services.


  The Stackbilt LLC catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Stackbilt LLC''s developer surface includes CLI, authentication, getting-started guide, documentation, API reference, engineering blog, pricing, and 22 more developer resources.'
plans:
- name: Stackbilt LLC Plans Pricing
  plan_count: 3
  slug: stackbilder-com-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Stackbilt LLC API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 1
  slug: stackbilder-com-rules
score:
  band: developing
  composite: 44.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.55
      facet: regulatory
      mean: 15.1
      score: 32.1
      weight: 0.15
    base: 42.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.87
  coverage:
    artifact_dirs: 22
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 48.8
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.9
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
    score: 32.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Stackbilt LLC Authentication
  slug: stackbilder-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Stackbilt LLC Domain Security
  slug: stackbilder-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Stackbilt LLC Vulnerability Disclosure
  slug: stackbilder-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Stackbilt LLC Trust Center
  slug: stackbilder-com-trust-center
  summary_line: SOC 2
slug: stackbilder-com
tags:
- Artificial Intelligence
- Security
- Platform
- Production
- Services
website: https://stackbilder.com/
---
