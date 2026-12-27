---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for email aliasing, encrypted file sharing, and confidential forms.
  name: anon.li API
  slug: anon-li-api-2
- description: 'anon.li API as documented publicly: 36 operations. Contract generated from the documentation by API Evangelist (2026-11-06); not the provider''s own document.'
  name: anon.li API
  slug: anon-li-api
artifact_total: 15
common:
- group: operate
  href: https://artifacts.apis.io/anon-li/rate-limits/anon-li-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/anon-li-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/anon-li/plans/anon-li-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anon-li-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/anon-li/rules/anon-li-rules.yml
  title: ''
  type: Spectral
  url: rules/anon-li-rules.yml
- group: design
  href: https://artifacts.apis.io/anon-li/json-ld/anon-li-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/anon-li-context.jsonld
- group: design
  href: https://artifacts.apis.io/anon-li/vocabulary/anon-li-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/anon-li-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/anon-li/data-model/anon-li-data-model.yml
  title: ''
  type: DataModel
  url: data-model/anon-li-data-model.yml
- group: build
  href: https://artifacts.apis.io/anon-li/cli/anon-li-cli.yml
  title: ''
  type: CLI
  url: cli/anon-li-cli.yml
- group: auth
  href: https://artifacts.apis.io/anon-li/authentication/anon-li-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anon-li-authentication.yml
- group: design
  href: https://artifacts.apis.io/anon-li/errors/anon-li-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/anon-li-problem-types.yml
- group: design
  href: https://artifacts.apis.io/anon-li/conformance/anon-li-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anon-li-conformance.yml
- group: agent
  href: https://artifacts.apis.io/anon-li/llms/anon-li-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anon-li-llms.txt
- group: agent
  href: https://artifacts.apis.io/anon-li/well-known/anon-li-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anon-li-well-known.yml
- group: other
  href: https://artifacts.apis.io/anon-li/hosts/anon-li-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anon-li-hosts.yml
- group: other
  href: https://artifacts.apis.io/anon-li/vendors/anon-li-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anon-li-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://anon.li/security
- group: auth
  href: https://artifacts.apis.io/anon-li/security/anon-li-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/anon-li-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/anon-li/security/anon-li-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anon-li-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anon.li
- group: docs
  title: ''
  type: Documentation
  url: https://anon.li/docs/api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://anon.li/docs
- group: docs
  title: ''
  type: APIReference
  url: https://anon.li/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://anon.li/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://anon.li/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://anon.li/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://anon.li/privacy
- group: company
  title: ''
  type: Blog
  url: https://anon.li/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/anondotli
- group: start
  title: ''
  type: SignUp
  url: https://anon.li/login
- group: commercial
  href: https://artifacts.apis.io/anon-li/terms/anon-li-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anon-li-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anon-li/privacy/anon-li-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anon-li-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anon-li/eligibility/anon-li-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anon-li-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/anon-li/data-license/anon-li-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/anon-li-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://anon.li/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-07'
  detail: Public API documentation exists but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable spec is published.
  evidence:
  - status: 200
    url: https://anon.li/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-06'
description: anon.li provides privacy-first email aliasing, end-to-end encrypted file sharing, and confidential forms, allowing users to protect their identity by forwarding email without exposing personal addresses, sharing files with client‑side encryption, and collecting responses that only they can decrypt.
image: https://anon.li/og-image.png
json_schemas:
- name: GetApiV1FormIdResponse
  property_count: 15
  slug: anon-li-get-api-v1-form-id-response
- name: PatchApiV1FormIdRequest
  property_count: 19
  slug: anon-li-patch-api-v1-form-id-request
- name: PostApiV1DomainResponse
  property_count: 2
  slug: anon-li-post-api-v1-domain-response
- name: PostApiV1DropResponse
  property_count: 2
  slug: anon-li-post-api-v1-drop-response
- name: PostApiV1FormIdSubmitRequest
  property_count: 8
  slug: anon-li-post-api-v1-form-id-submit-request
- name: PostApiV1FormRequest
  property_count: 18
  slug: anon-li-post-api-v1-form-request
jsonld:
- class_count: 41
  name: Anon Li Context
  property_count: 77
  slug: anon-li-context
layout: provider
modified: '2026-11-06'
name: anon.li
nav: Providers
network: true
overview: 'anon.li is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Privacy, Email, Encryption, and File Sharing.


  The anon.li catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  anon.li''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 26 more developer resources.'
plans:
- name: anon.li Plans Pricing
  plan_count: 1
  slug: anon-li-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: anon.li Rate Limits
  slug: anon-li-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: anon.li API Rules
  rule_count: 44
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 3
  slug: anon-li-rules
score:
  band: developing
  composite: 50.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 48.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.6
  coverage:
    artifact_dirs: 35
    catalog_earned: 73.8
    catalog_earned_first_party: 16.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 66.7
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.6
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
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/anon-li/anon-li-2026-12-08T192306.png
security:
- kind: authentication
  name: anon.li Authentication
  slug: anon-li-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: anon.li Domain Security
  slug: anon-li-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: anon.li Vulnerability Disclosure
  slug: anon-li-vulnerability-disclosure
  summary_line: no policy recorded
slug: anon-li
tags:
- Company
- Privacy
- Email
- Encryption
- File Sharing
- Forms
website: https://anon.li
---
