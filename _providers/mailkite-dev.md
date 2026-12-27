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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: documented
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 45.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.mailkite.dev
  baseurl_source: declared
  conformant_ops: 3
  description: 'mailkite-dev API as documented publicly: 38 operations. Contract generated from the documentation by API Evangelist (2026-10-29); not the provider''s own document.'
  name: mailkite-dev API
  slug: mailkite-dev-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/mailkite-dev/mcp/mailkite-dev-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/mailkite-dev-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/mailkite-dev/plans/mailkite-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mailkite-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mailkite-dev/rules/mailkite-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/mailkite-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/mailkite-dev/json-ld/mailkite-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mailkite-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/mailkite-dev/vocabulary/mailkite-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mailkite-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mailkite-dev/data-model/mailkite-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mailkite-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/mailkite-dev/conventions/mailkite-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mailkite-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/mailkite-dev/conventions/mailkite-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mailkite-dev-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://mailkite.dev/security/
- group: auth
  href: https://artifacts.apis.io/mailkite-dev/authentication/mailkite-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mailkite-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/mailkite-dev/conformance/mailkite-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mailkite-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mailkite-dev/llms/mailkite-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mailkite-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/mailkite-dev/well-known/mailkite-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mailkite-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/mailkite-dev/well-known/mailkite-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mailkite-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/mailkite-dev/hosts/mailkite-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mailkite-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/mailkite-dev/vendors/mailkite-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mailkite-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/mailkite-dev/packages/mailkite-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/mailkite-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/mailkite-dev/packages/mailkite-dev-packages.yml
  title: ''
  type: Packages
  url: packages/mailkite-dev-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://mailkite.dev/api/webhooks
- group: operate
  title: ''
  type: StatusPage
  url: https://mailkite.dev/status
- group: auth
  title: ''
  type: Security
  url: https://mailkite.dev/security
- group: start
  title: ''
  type: Sandbox
  url: https://mailkite.dev/playground
- group: operate
  title: ''
  type: ChangeLog
  url: https://mailkite.dev/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.mailkite.dev</span
- group: auth
  href: https://artifacts.apis.io/mailkite-dev/security/mailkite-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mailkite-dev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mailkite-dev/security/mailkite-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mailkite-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mailkite-dev/security/mailkite-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailkite-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mailkite.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://mailkite.dev/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://mailkite.dev/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://mailkite.dev/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://mailkite.dev/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mailkite
- group: commercial
  title: ''
  type: Pricing
  url: https://mailkite.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mailkite.dev/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mailkite.dev/privacy/
- group: commercial
  href: https://artifacts.apis.io/mailkite-dev/terms/mailkite-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mailkite-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mailkite-dev/privacy/mailkite-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mailkite-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mailkite-dev/compliance/mailkite-dev-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mailkite-dev-compliance.yml
- group: other
  href: https://artifacts.apis.io/mailkite-dev/eligibility/mailkite-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mailkite-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mailkite-dev/ai-preferences/mailkite-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mailkite-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mailkite-dev/data-license/mailkite-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mailkite-dev-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mailkite/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mailkite/server
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mailkite/claude-code
coverage:
  checked: '2026-10-29'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 307
    url: https://mailkite.dev/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: MailKite provides an email API platform for developers and teams, offering shared inboxes, agent inboxes, and deliverability tools. It supports integration with various frameworks and languages, includes a self‑hosted open‑source mail server, and offers pricing plans for startups to enterprises. The service emphasizes easy setup, robust deliverability, and a playground for testing email flows.
finops:
- has_sources: true
  method: derived
  name: mailkite-dev Finops
  primary_unit: seat
  service_category: ''
  slug: mailkite-dev-finops
  template: false
image: https://mailkite.dev/og-default.png
json_schemas:
- name: GetApiAppPasswordsResponse
  property_count: 11
  slug: mailkite-dev-get-api-app-passwords-response
- name: GetApiBillingUsageResponse
  property_count: 14
  slug: mailkite-dev-get-api-billing-usage-response
- name: GetApiKeysScopedResponse
  property_count: 8
  slug: mailkite-dev-get-api-keys-scoped-response
- name: GetApiListsIdContactsResponse
  property_count: 20
  slug: mailkite-dev-get-api-lists-id-contacts-response
- name: GetApiRoutesResponse
  property_count: 19
  slug: mailkite-dev-get-api-routes-response
- name: PostV1EventsRequest
  property_count: 6
  slug: mailkite-dev-post-v1-events-request
jsonld:
- class_count: 50
  name: Mailkite Dev Context
  property_count: 106
  slug: mailkite-dev-context
layout: provider
modified: '2026-10-29'
name: mailkite-dev
nav: Providers
network: true
overview: 'mailkite-dev is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email, Software-as-a-Service, and Communications.


  The mailkite-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  mailkite-dev''s developer surface includes authentication, sandbox, changelog, documentation, API reference, getting-started guide, engineering blog, and 38 more developer resources.'
plans:
- name: mailkite-dev Plans Pricing
  plan_count: 4
  slug: mailkite-dev-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: mailkite-dev API Rules
  rule_count: 13
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 2
  slug: mailkite-dev-rules
score:
  band: strong
  composite: 57.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    base: 54.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.73
  coverage:
    artifact_dirs: 34
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 22.0
    contract_quality: 26.5
    developer_ergonomics: 66.7
    discoverability: 76.7
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mailkite-dev/mailkite-dev-2026-11-03T135248.png
security:
- kind: authentication
  name: mailkite-dev Authentication
  slug: mailkite-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: mailkite-dev Domain Security
  slug: mailkite-dev-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: mailkite-dev Vulnerability Disclosure
  slug: mailkite-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: mailkite-dev Trust Center
  slug: mailkite-dev-trust-center
  summary_line: SOC 2, PCI DSS, GDPR
slug: mailkite-dev
tags:
- Company
- Email
- Software-as-a-Service
- Communications
website: https://mailkite.dev/
---
