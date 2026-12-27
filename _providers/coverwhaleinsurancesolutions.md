---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 1
  name: Cover Whale Agentic Access
  operation_count: 43
  slug: coverwhaleinsurancesolutions-agentic-access
  summary_line: 43 operations · 28 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.coverwhale.dev/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Authenticating & Interacting with the API
  name: Cover Whale Authentication API
  slug: coverwhaleinsurancesolutions-authentication-api
- baseURL: https://api.coverwhale.dev/v1
  baseurl_source: declared
  description: The Binding API from Cover Whale — 1 operation(s) for binding.
  name: Cover Whale Binding API
  slug: coverwhaleinsurancesolutions-binding-api
- baseURL: https://api.coverwhale.dev/v1
  baseurl_source: declared
  description: The Policy Lifecycle API from Cover Whale — 7 operation(s) for policy lifecycle.
  name: Cover Whale Policy Lifecycle API
  slug: coverwhaleinsurancesolutions-policy-lifecycle-api
- baseURL: https://api.coverwhale.dev/v1
  baseurl_source: declared
  description: The Quoting API from Cover Whale — 5 operation(s) for quoting.
  name: Cover Whale Quoting API
  slug: coverwhaleinsurancesolutions-quoting-api
- baseURL: https://api.coverwhale.dev/v1
  baseurl_source: declared
  description: The Reference Data API from Cover Whale — 1 operation(s) for reference data.
  name: Cover Whale Reference Data API
  slug: coverwhaleinsurancesolutions-reference-data-api
- baseURL: https://api.coverwhale.dev/v1
  baseurl_source: declared
  description: The Submission Data API from Cover Whale — 13 operation(s) for submission data.
  name: Cover Whale Submission Data API
  slug: coverwhaleinsurancesolutions-submission-data-api
- baseURL: https://api.coverwhale.dev/v1
  baseurl_source: declared
  description: The Submissions API from Cover Whale — 4 operation(s) for submissions.
  name: Cover Whale Submissions API
  slug: coverwhaleinsurancesolutions-submissions-api
- baseURL: https://api.coverwhale.dev/v1
  baseurl_source: declared
  description: The Webhooks API from Cover Whale — 3 operation(s) for webhooks.
  name: Cover Whale Webhooks API
  slug: coverwhaleinsurancesolutions-webhooks-api
artifact_total: 24
asyncapis:
- description: ''
  name: Coverwhaleinsurancesolutions Webhooks
  slug: coverwhaleinsurancesolutions-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/finops/coverwhaleinsurancesolutions-finops.yml
  title: ''
  type: FinOps
  url: finops/coverwhaleinsurancesolutions-finops.yml
- group: other
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/capabilities/coverwhaleinsurancesolutions-capability-edges.yml
  title: Cover Whale Business Capability Map
  type: X-CapabilityMap
  url: capabilities/coverwhaleinsurancesolutions-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/agentic-access/coverwhaleinsurancesolutions-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coverwhaleinsurancesolutions-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/rate-limits/coverwhaleinsurancesolutions-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coverwhaleinsurancesolutions-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/rules/coverwhaleinsurancesolutions-rules.yml
  title: ''
  type: Spectral
  url: rules/coverwhaleinsurancesolutions-rules.yml
- group: design
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/json-ld/coverwhaleinsurancesolutions-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/coverwhaleinsurancesolutions-context.jsonld
- group: design
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/vocabulary/coverwhaleinsurancesolutions-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coverwhaleinsurancesolutions-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/asyncapi/coverwhaleinsurancesolutions-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/coverwhaleinsurancesolutions-webhooks.yml
- group: design
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/data-model/coverwhaleinsurancesolutions-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coverwhaleinsurancesolutions-data-model.yml
- group: design
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/conventions/coverwhaleinsurancesolutions-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/coverwhaleinsurancesolutions-conventions.yml
- group: design
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/conventions/coverwhaleinsurancesolutions-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coverwhaleinsurancesolutions-conventions.yml
- group: start
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/sandbox/coverwhaleinsurancesolutions-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/coverwhaleinsurancesolutions-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/security/coverwhaleinsurancesolutions-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/coverwhaleinsurancesolutions-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/lifecycle/coverwhaleinsurancesolutions-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/coverwhaleinsurancesolutions-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/lifecycle/coverwhaleinsurancesolutions-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coverwhaleinsurancesolutions-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/errors/coverwhaleinsurancesolutions-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coverwhaleinsurancesolutions-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/conformance/coverwhaleinsurancesolutions-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coverwhaleinsurancesolutions-conformance.yml
- group: other
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/overlays/coverwhaleinsurancesolutions-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coverwhaleinsurancesolutions-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/llms/coverwhaleinsurancesolutions-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coverwhaleinsurancesolutions-llms.txt
- group: other
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/a2a/coverwhaleinsurancesolutions-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/coverwhaleinsurancesolutions-a2a.yml
- group: auth
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/well-known/coverwhaleinsurancesolutions-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/coverwhaleinsurancesolutions-security.txt
- group: auth
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/well-known/coverwhaleinsurancesolutions-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/coverwhaleinsurancesolutions-app-security.txt
- group: auth
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/well-known/coverwhaleinsurancesolutions-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/coverwhaleinsurancesolutions-api-security.txt
- group: agent
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/well-known/coverwhaleinsurancesolutions-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coverwhaleinsurancesolutions-well-known.yml
- group: build
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/packages/coverwhaleinsurancesolutions-packages.yml
  title: ''
  type: SDKs
  url: packages/coverwhaleinsurancesolutions-packages.yml
- group: build
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/packages/coverwhaleinsurancesolutions-packages.yml
  title: ''
  type: Packages
  url: packages/coverwhaleinsurancesolutions-packages.yml
- group: auth
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/authentication/coverwhaleinsurancesolutions-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coverwhaleinsurancesolutions-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://coverwhale.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.coverwhale.com/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.coverwhale.com/api-reference/authentication/check-api-health
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.coverwhale.com/quickstart
- group: start
  title: ''
  type: SignUp
  url: https://coverwhale.com/brokers/signup
- group: start
  title: ''
  type: Login
  url: https://app.coverwhale.com/login
- group: company
  title: ''
  type: Newsroom
  url: https://coverwhale.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coverwhale.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coverwhale.com/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CoverWhale
- group: auth
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/security/coverwhaleinsurancesolutions-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/coverwhaleinsurancesolutions-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/hosts/coverwhaleinsurancesolutions-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/coverwhaleinsurancesolutions-hosts.yml
- group: other
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/vendors/coverwhaleinsurancesolutions-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/coverwhaleinsurancesolutions-vendors.yml
- group: auth
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/security/coverwhaleinsurancesolutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coverwhaleinsurancesolutions-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/terms/coverwhaleinsurancesolutions-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coverwhaleinsurancesolutions-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/privacy/coverwhaleinsurancesolutions-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coverwhaleinsurancesolutions-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/eligibility/coverwhaleinsurancesolutions-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coverwhaleinsurancesolutions-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/ai-preferences/coverwhaleinsurancesolutions-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coverwhaleinsurancesolutions-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/coverwhaleinsurancesolutions/data-license/coverwhaleinsurancesolutions-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coverwhaleinsurancesolutions-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.coverwhale.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.coverwhale.com/.well-known/skills/index.json
coverage:
  checked: '2026-12-18'
  detail: Cover Whale website provides no developer portal or API documentation.
  evidence:
  - status: 200
    url: https://coverwhale.com
  reason: no-developer-program
  state: none
created: '2026-10-11'
description: Cover Whale is a commercial auto insurtech that quotes, binds, and issues policies through an always-on underwriting engine called DriveSmart. The platform pre-fills DOT and fleet data, pulls real-time driver and vehicle records, analyzes telematics for safety trends, and reviews loss runs so brokers can produce a bindable quote in an average of eighteen minutes rather than two to five days. It pairs instant policy issuance with continuous underwriting, digital driver coaching for more than sixteen thousand drivers, and A-rated carrier partnerships. The company (legally Cover Whale Insurance Solutions, founded 2019) publishes a public REST API at docs.coverwhale.com covering authentication, quoting, submissions, policy lifecycle, endorsements, and webhook subscriptions.
finops:
- has_sources: true
  method: derived
  name: Cover Whale Finops
  primary_unit: ''
  service_category: ''
  slug: coverwhaleinsurancesolutions-finops
  template: true
image: https://coverwhale.comog-image.png
json_schemas:
- name: CancellationNoticeDecision
  property_count: 29
  slug: coverwhaleinsurancesolutions-cancellation-notice-decision
jsonld:
- class_count: 4
  name: Coverwhaleinsurancesolutions Context
  property_count: 39
  slug: coverwhaleinsurancesolutions-context
layout: provider
modified: '2026-11-04'
name: Cover Whale
nav: Providers
network: true
overview: 'Cover Whale publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Authentication API, Binding API, Policy Lifecycle API, and 5 more. Tagged areas include Insurance, Commercial Auto Insurance, Insurtech, Underwriting, and Telematics.


  The Cover Whale catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Cover Whale''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, signup flow, and 43 more developer resources.'
plans:
- name: Cover Whale Plans Pricing
  plan_count: 0
  slug: coverwhaleinsurancesolutions-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 3
  name: Cover Whale Rate Limits
  slug: coverwhaleinsurancesolutions-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Cover Whale API Rules
  rule_count: 61
  severity_counts:
    error: 48
    hint: 0
    info: 4
    warn: 9
  slug: coverwhaleinsurancesolutions-rules
score:
  band: strong
  composite: 58.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 16.6
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.15
  coverage:
    artifact_dirs: 42
    catalog_earned: 68.2
    catalog_earned_first_party: 12.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 68.2
    developer_ergonomics: 55.2
    discoverability: 85.7
    operational_transparency: 57.1
  previous_composite: 58.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Cover Whale Authentication
  slug: coverwhaleinsurancesolutions-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Cover Whale Domain Security
  slug: coverwhaleinsurancesolutions-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cover Whale Vulnerability Disclosure
  slug: coverwhaleinsurancesolutions-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: bind-a-quoted-policy
  slug: coverwhaleinsurancesolutions-bind-a-quoted-policy
  url: https://artifacts.apis.io/coverwhaleinsurancesolutions/skills/coverwhaleinsurancesolutions-bind-a-quoted-policy.md
- name: cancel-or-reinstate-a-policy
  slug: coverwhaleinsurancesolutions-cancel-or-reinstate-a-policy
  url: https://artifacts.apis.io/coverwhaleinsurancesolutions/skills/coverwhaleinsurancesolutions-cancel-or-reinstate-a-policy.md
- name: create-a-mid-term-endorsement
  slug: coverwhaleinsurancesolutions-create-a-mid-term-endorsement
  url: https://artifacts.apis.io/coverwhaleinsurancesolutions/skills/coverwhaleinsurancesolutions-create-a-mid-term-endorsement.md
- name: manage-webhook-subscriptions
  slug: coverwhaleinsurancesolutions-manage-webhook-subscriptions
  url: https://artifacts.apis.io/coverwhaleinsurancesolutions/skills/coverwhaleinsurancesolutions-manage-webhook-subscriptions.md
- name: quote-a-commercial-auto-submission
  slug: coverwhaleinsurancesolutions-quote-a-commercial-auto-submission
  url: https://artifacts.apis.io/coverwhaleinsurancesolutions/skills/coverwhaleinsurancesolutions-quote-a-commercial-auto-submission.md
slug: coverwhaleinsurancesolutions
tags:
- Insurance
- Commercial Auto Insurance
- Insurtech
- Underwriting
- Telematics
- Risk Management
- Fleet Safety
- Policy Lifecycle
- Webhook
- Company
website: https://coverwhale.com/
---
