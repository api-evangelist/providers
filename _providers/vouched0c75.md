---
access_model:
  confidence: high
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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 43.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Vouched Agentic Access
  operation_count: 20
  slug: vouched0c75-agentic-access
  summary_line: 20 operations · 12 acting
api_count: 1
apis:
- baseURL: https://verify.vouched.id
  baseurl_source: declared
  description: This is the section where you will do actions for all things related to AML.
  name: Vouched Aml API
  slug: vouched0c75-aml-api
- baseURL: https://verify.vouched.id
  baseurl_source: declared
  description: This is the section where you will do actions for all things related to CrossCheck.
  name: Vouched Crosscheck API
  slug: vouched0c75-crosscheck-api
- baseURL: https://verify.vouched.id
  baseurl_source: declared
  description: This is the section for Dob related jobs.
  name: Vouched Dob API
  slug: vouched0c75-dob-api
- baseURL: https://verify.vouched.id
  baseurl_source: declared
  description: This is the section where you can get information about supported identification documents.
  name: Vouched Documents API
  slug: vouched0c75-documents-api
- baseURL: https://verify.vouched.id
  baseurl_source: declared
  description: This is the section where you can complete and send Invites to users.
  name: Vouched Invites API
  slug: vouched0c75-invites-api
- baseURL: https://verify.vouched.id
  baseurl_source: declared
  description: This is the section where you will do actions for all things related to running, completing, and getting the results of Jobs.
  name: Vouched Jobs API
  slug: vouched0c75-jobs-api
- baseURL: https://verify.vouched.id
  baseurl_source: declared
  description: This is the section for Private SSN related jobs.
  name: Vouched Ssn API
  slug: vouched0c75-ssn-api
- baseURL: https://verify.vouched.id
  baseurl_source: declared
  description: This is the section for TIN related jobs.
  name: Vouched Tin API
  slug: vouched0c75-tin-api
artifact_total: 25
asyncapis:
- description: ''
  name: Vouched0C75 Webhooks
  slug: vouched0c75-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/vouched0c75/agentic-access/vouched0c75-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vouched0c75-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/vouched0c75/plans/vouched0c75-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vouched0c75-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vouched0c75/rules/vouched0c75-rules.yml
  title: ''
  type: Spectral
  url: rules/vouched0c75-rules.yml
- group: design
  href: https://artifacts.apis.io/vouched0c75/json-ld/vouched0c75-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vouched0c75-context.jsonld
- group: design
  href: https://artifacts.apis.io/vouched0c75/vocabulary/vouched0c75-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vouched0c75-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vouched0c75/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vouched0c75/asyncapi/vouched0c75-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vouched0c75-webhooks.yml
- group: design
  href: https://artifacts.apis.io/vouched0c75/data-model/vouched0c75-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vouched0c75-data-model.yml
- group: operate
  href: https://artifacts.apis.io/vouched0c75/changelog/vouched0c75-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vouched0c75-changelog.yml
- group: start
  href: https://artifacts.apis.io/vouched0c75/sandbox/vouched0c75-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/vouched0c75-sandbox.yml
- group: design
  href: https://artifacts.apis.io/vouched0c75/errors/vouched0c75-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vouched0c75-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vouched0c75/conformance/vouched0c75-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vouched0c75-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vouched0c75/llms/vouched0c75-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vouched0c75-llms.txt
- group: agent
  href: https://artifacts.apis.io/vouched0c75/well-known/vouched0c75-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vouched0c75-well-known.yml
- group: other
  href: https://artifacts.apis.io/vouched0c75/hosts/vouched0c75-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vouched0c75-hosts.yml
- group: other
  href: https://artifacts.apis.io/vouched0c75/vendors/vouched0c75-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vouched0c75-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.vouched.id
- group: operate
  title: ''
  type: Support
  url: https://www.vouched.id/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vouched.id/
- group: start
  title: ''
  type: SignUp
  url: https://www.vouched.id/sign-up?hsLang=en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vouched.id/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.vouched.id/learn/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vouched
- group: company
  title: ''
  type: Blog
  url: https://www.vouched.id/learn/blog/kyc-status-check
- group: docs
  title: ''
  type: APIReference
  url: https://docs.vouched.id/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.vouched.id/docs/overview
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vouched.id/
- group: auth
  href: https://artifacts.apis.io/vouched0c75/authentication/vouched0c75-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vouched0c75-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vouched0c75/security/vouched0c75-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vouched0c75-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vouched.id
created: '2026-12-24'
description: Vouched provides identity verification and assurance solutions for enterprises, enabling verification of individuals, agents, and AI-driven interactions. Their platform offers KYA (Know Your Agent) services, biometric and document checks, AML screening, and white‑label options across health, finance, automotive, and other industries. Vouched also supplies a REST API and SDKs for integration, with sandbox keys available on request.
json_schemas:
- name: aml_v2_request
  property_count: 34
  slug: vouched0c75-aml-v2-request
- name: body_2
  property_count: 22
  slug: vouched0c75-body-2
- name: private_ssn_request
  property_count: 9
  slug: vouched0c75-private-ssn-request
- name: response_1
  property_count: 22
  slug: vouched0c75-response-1
- name: send_invite
  property_count: 25
  slug: vouched0c75-send-invite
- name: updatejob_inputs
  property_count: 18
  slug: vouched0c75-updatejob-inputs
jsonld:
- class_count: 64
  name: Vouched0C75 Context
  property_count: 261
  slug: vouched0c75-context
layout: provider
modified: '2026-12-24'
name: Vouched
nav: Providers
network: true
overview: 'Vouched publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Aml API, Crosscheck API, Dob API, and 5 more. Tagged areas include Identity, Verification, KYA, and Platform.


  The Vouched catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Vouched''s developer surface includes changelog, sandbox, support, signup flow, engineering blog, API reference, getting-started guide, and 23 more developer resources.'
plans:
- name: Vouched Plans Pricing
  plan_count: 8
  slug: vouched0c75-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Vouched API Rules
  rule_count: 60
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 8
  slug: vouched0c75-rules
score:
  band: strong
  composite: 58.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 55.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.91
  coverage:
    artifact_dirs: 24
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 81.6
    developer_ergonomics: 55.2
    discoverability: 62.5
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 27.8
security:
- kind: authentication
  name: Vouched Authentication
  slug: vouched0c75-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Vouched Domain Security
  slug: vouched0c75-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: vouched0c75-aml-submit-and-retrieve
  slug: vouched0c75-aml-submit-and-retrieve
  url: https://artifacts.apis.io/vouched0c75/skills/vouched0c75-aml-submit-and-retrieve.md
- name: vouched0c75-manage-invites
  slug: vouched0c75-manage-invites
  url: https://artifacts.apis.io/vouched0c75/skills/vouched0c75-manage-invites.md
- name: vouched0c75-submit-and-download-job
  slug: vouched0c75-submit-and-download-job
  url: https://artifacts.apis.io/vouched0c75/skills/vouched0c75-submit-and-download-job.md
- name: vouched0c75-tin-verify-and-retrieve
  slug: vouched0c75-tin-verify-and-retrieve
  url: https://artifacts.apis.io/vouched0c75/skills/vouched0c75-tin-verify-and-retrieve.md
slug: vouched0c75
tags:
- Identity
- Verification
- KYA
- Platform
website: https://www.vouched.id
---
