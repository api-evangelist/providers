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
- description: Public API for PromptOT platform, providing endpoints to manage prompts, libraries, and usage metrics.
  name: PromptOT API
  slug: promptot-api
- baseURL: https://mcp.promptot.com
  baseurl_source: declared
  description: 'PromptOT API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-22); not the provider''s own document.'
  name: PromptOT API
  slug: promptot-com-api
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/promptot-com/plans/promptot-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/promptot-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/promptot-com/rules/promptot-com-rules.yml
  title: ''
  type: Spectral
  url: rules/promptot-com-rules.yml
- group: design
  href: https://artifacts.apis.io/promptot-com/json-ld/promptot-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/promptot-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/promptot-com/vocabulary/promptot-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/promptot-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/promptot-com/data-model/promptot-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/promptot-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/promptot-com/changelog/promptot-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/promptot-com-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.promptot.com/security
- group: auth
  href: https://artifacts.apis.io/promptot-com/authentication/promptot-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/promptot-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/promptot-com/conformance/promptot-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/promptot-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/promptot-com/llms/promptot-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/promptot-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/promptot-com/well-known/promptot-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/promptot-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/promptot-com/hosts/promptot-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/promptot-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/promptot-com/vendors/promptot-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/promptot-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.promptot.com/status
- group: auth
  title: ''
  type: Security
  url: https://www.promptot.com/security
- group: start
  title: ''
  type: Login
  url: https://www.promptot.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.promptot.com/changelog
- group: auth
  href: https://artifacts.apis.io/promptot-com/security/promptot-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/promptot-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/promptot-com/security/promptot-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/promptot-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/promptot-com/security/promptot-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/promptot-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.promptot.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.promptot.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.promptot.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.promptot.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.promptot.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.promptot.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.promptot.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.promptot.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.promptot.com/privacy
coverage:
  detail: API spec endpoint returns 401 Unauthorized, indicating authentication is required.
  evidence:
  - status: 401
    url: https://api.promptot.com/api/v1/openapi.json
  reason: auth-required
  state: gated
created: '2026-11-21'
description: PromptOT provides a Prompt Management Platform that treats prompts as first‑class infrastructure. It enables teams to compose, version, and deliver prompts via a clean API, offering collaboration tools, version control, and safe rollout of AI features. The platform aims to replace scattered hard‑coded prompt strings with a centralized, observable service, improving reliability and developer productivity across applications.
image: https://www.promptot.com/opengraph-image.jpg?opengraph-image.5503fc36.jpg
json_schemas:
- name: GetApiOauthWellKnownOauthAuthorizationServerResponse
  property_count: 8
  slug: promptot-com-get-api-oauth-well-known-oauth-authorization-server-response
- name: GetApiOauthWellKnownOauthProtectedResourceResponse
  property_count: 4
  slug: promptot-com-get-api-oauth-well-known-oauth-protected-resource-response
- name: GetApiV1PromptsCustomerSupportCompiledResponse
  property_count: 2
  slug: promptot-com-get-api-v1-prompts-customer-support-compiled-response
- name: GetV1PromptsIdResponse
  property_count: 7
  slug: promptot-com-get-v1-prompts-id-response
- name: GetV1PromptsResponse
  property_count: 4
  slug: promptot-com-get-v1-prompts-response
- name: GetV1PromptsSlugCompiledResponse
  property_count: 6
  slug: promptot-com-get-v1-prompts-slug-compiled-response
jsonld:
- class_count: 7
  name: Promptot Com Context
  property_count: 29
  slug: promptot-com-context
layout: provider
modified: '2026-11-21'
name: PromptOT
nav: Providers
network: true
overview: 'PromptOT is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Platform, Prompt Management, Collaboration, and Developer Tools.


  The PromptOT catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PromptOT''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 22 more developer resources.'
plans:
- name: PromptOT Plans Pricing
  plan_count: 3
  slug: promptot-com-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: PromptOT API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: promptot-com-rules
score:
  band: developing
  composite: 50.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 47.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.67
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.7
  provenance:
    conformance: first-party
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
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PromptOT Authentication
  slug: promptot-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: PromptOT Domain Security
  slug: promptot-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PromptOT Vulnerability Disclosure
  slug: promptot-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: PromptOT Trust Center
  slug: promptot-com-trust-center
  summary_line: SOC 2, GDPR
slug: promptot-com
tags:
- Artificial Intelligence
- Platform
- Prompt Management
- Collaboration
- Developer Tools
website: https://www.promptot.com/
---
