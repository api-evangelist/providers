---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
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
    operation_distinctiveness: false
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
  score: 30.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: SnapHost provides a private link sharing API for AI‑generated reports, dashboards and decks. No authentication is required for public links.
  name: SnapHost API
  slug: snaphost-api
- baseURL: https://app.snaphost.ai
  baseurl_source: declared
  description: 'SnapHost API as documented publicly: 15 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: SnapHost API
  slug: snaphost-ai-api
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/snaphost-ai/plans/snaphost-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/snaphost-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/snaphost-ai/rules/snaphost-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/snaphost-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/snaphost-ai/json-ld/snaphost-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/snaphost-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/snaphost-ai/vocabulary/snaphost-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/snaphost-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/snaphost-ai/data-model/snaphost-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/snaphost-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/snaphost-ai/changelog/snaphost-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/snaphost-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/snaphost-ai/conventions/snaphost-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/snaphost-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://snaphost.ai/security
- group: auth
  href: https://artifacts.apis.io/snaphost-ai/authentication/snaphost-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/snaphost-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/snaphost-ai/conformance/snaphost-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/snaphost-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/snaphost-ai/llms/snaphost-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/snaphost-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/snaphost-ai/well-known/snaphost-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/snaphost-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/snaphost-ai/hosts/snaphost-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/snaphost-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/snaphost-ai/vendors/snaphost-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/snaphost-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://snaphost.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://snaphost.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://snaphost.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://snaphost.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.snaphost.ai/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://snaphost.ai/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://snaphost.ai/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://snaphost.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://snaphost.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://snaphost.ai/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/snaphost-ai/security/snaphost-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/snaphost-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/snaphost-ai/security/snaphost-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/snaphost-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/snaphost-ai/security/snaphost-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snaphost-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://snaphost.ai/
coverage:
  checked: '2026-11-25'
  detail: Documentation pages exist but no OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL contract was found.
  evidence:
  - status: 200
    url: https://snaphost.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: SnapHost (snaphost.ai) turns what your AI builds into a private link for named people. The report, dashboard or deck your AI made becomes a page that opens in any browser, for the people you name and nobody else. No account, no password required.
image: https://snaphost.ai/opengraph-image?6c7b6a139a75095b
json_schemas:
- name: GetApiV1SitesSiteIdResponse
  property_count: 4
  slug: snaphost-ai-get-api-v1-sites-site-id-response
- name: GetV1WebhooksResponse
  property_count: 6
  slug: snaphost-ai-get-v1-webhooks-response
- name: PostV1SitesRequest
  property_count: 4
  slug: snaphost-ai-post-v1-sites-request
- name: PostV1UploadsResponse
  property_count: 4
  slug: snaphost-ai-post-v1-uploads-response
- name: PostV1WebhooksResponse
  property_count: 7
  slug: snaphost-ai-post-v1-webhooks-response
- name: PutV1SitesIdRequest
  property_count: 3
  slug: snaphost-ai-put-v1-sites-id-request
jsonld:
- class_count: 12
  name: Snaphost Ai Context
  property_count: 20
  slug: snaphost-ai-context
layout: provider
modified: '2026-11-24'
name: SnapHost
nav: Providers
network: true
overview: 'SnapHost is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Private Link, Sharing, Software-as-a-Service, and No Auth.


  The SnapHost catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SnapHost''s developer surface includes changelog, authentication, pricing, documentation, engineering blog, getting-started guide, and 22 more developer resources.'
plans:
- name: SnapHost Plans Pricing
  plan_count: 3
  slug: snaphost-ai-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: SnapHost API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 1
  slug: snaphost-ai-rules
score:
  band: developing
  composite: 46.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.02
      facet: regulatory
      mean: 15.1
      score: 35.2
      weight: 0.15
    base: 43.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.14
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 44.2
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SnapHost Authentication
  slug: snaphost-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SnapHost Domain Security
  slug: snaphost-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SnapHost Vulnerability Disclosure
  slug: snaphost-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: SnapHost Trust Center
  slug: snaphost-ai-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
slug: snaphost-ai
tags:
- Artificial Intelligence
- Private Link
- Sharing
- Software-as-a-Service
- No Auth
website: https://snaphost.ai/
---
