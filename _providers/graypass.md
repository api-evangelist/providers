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
  band: agent-native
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
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 2
  name: GrayPass Agentic Access
  operation_count: 46
  slug: graypass-agentic-access
  summary_line: 46 operations · 29 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://app.graypass.org
  baseurl_source: declared
  description: The canonical API from GrayPass, for canonical.
  name: GrayPass Canonical API
  slug: graypass-canonical-api
- baseURL: https://app.graypass.org
  baseurl_source: declared
  description: The public API from GrayPass, for public.
  name: GrayPass Public API
  slug: graypass-public-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/graypass/agentic-access/graypass-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/graypass-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/graypass/plans/graypass-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/graypass-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/graypass/rules/graypass-rules.yml
  title: ''
  type: Spectral
  url: rules/graypass-rules.yml
- group: design
  href: https://artifacts.apis.io/graypass/json-ld/graypass-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/graypass-context.jsonld
- group: design
  href: https://artifacts.apis.io/graypass/vocabulary/graypass-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/graypass-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/graypass/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/graypass/data-model/graypass-data-model.yml
  title: ''
  type: DataModel
  url: data-model/graypass-data-model.yml
- group: design
  href: https://artifacts.apis.io/graypass/conventions/graypass-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/graypass-conventions.yml
- group: design
  href: https://artifacts.apis.io/graypass/conventions/graypass-conventions.yml
  title: ''
  type: Conventions
  url: conventions/graypass-conventions.yml
- group: start
  href: https://artifacts.apis.io/graypass/sandbox/graypass-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/graypass-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/graypass/lifecycle/graypass-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/graypass-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/graypass/lifecycle/graypass-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/graypass-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/graypass/errors/graypass-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/graypass-error-codes.yml
- group: design
  href: https://artifacts.apis.io/graypass/errors/graypass-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/graypass-problem-types.yml
- group: design
  href: https://artifacts.apis.io/graypass/conformance/graypass-conformance.yml
  title: ''
  type: Conformance
  url: conformance/graypass-conformance.yml
- group: other
  href: https://artifacts.apis.io/graypass/overlays/graypass-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/graypass-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/graypass/well-known/graypass-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/graypass-well-known.yml
- group: other
  href: https://artifacts.apis.io/graypass/hosts/graypass-hosts.yml
  title: ''
  type: Hosts
  url: hosts/graypass-hosts.yml
- group: other
  href: https://artifacts.apis.io/graypass/vendors/graypass-vendors.yml
  title: ''
  type: Vendors
  url: vendors/graypass-vendors.yml
- group: build
  href: https://artifacts.apis.io/graypass/packages/graypass-packages.yml
  title: ''
  type: SDKs
  url: packages/graypass-packages.yml
- group: build
  href: https://artifacts.apis.io/graypass/packages/graypass-packages.yml
  title: ''
  type: Packages
  url: packages/graypass-packages.yml
- group: auth
  href: https://artifacts.apis.io/graypass/authentication/graypass-authentication.yml
  title: ''
  type: Authentication
  url: authentication/graypass-authentication.yml
- group: auth
  href: https://artifacts.apis.io/graypass/security/graypass-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/graypass-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://graypass.com/
- group: docs
  title: ''
  type: Documentation
  url: https://app.graypass.org/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://app.graypass.org/docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://app.graypass.org/docs/get-started
- group: start
  title: ''
  type: Quickstart
  url: https://app.graypass.org/docs/quickstart
- group: design
  title: ''
  type: Webhooks
  url: https://app.graypass.org/docs/webhooks
- group: agent
  title: ''
  type: LLMsTxt
  url: https://app.graypass.org/docs/llms.txt
- group: operate
  title: ''
  type: StatusPage
  url: https://app.graypass.org/status
- group: start
  title: ''
  type: Login
  url: https://app.graypass.org/console/
- group: start
  title: ''
  type: SignUp
  url: https://graypass.com/evaluate
- group: start
  title: ''
  type: Demo
  url: https://app.graypass.org/demo/
- group: company
  title: ''
  type: Blog
  url: https://graypass.com/research
- group: company
  title: ''
  type: About
  url: https://graypass.com/company
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://graypass.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://graypass.com/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/graypass/
- group: other
  title: ''
  type: X
  url: https://x.com/graypasshq
- group: other
  title: ''
  type: Email
  url: mailto:founders@graypass.org
created: '2026-12-16'
description: GrayPass (YC F26) stops AI agents from taking unauthorized actions inside user accounts. Before a sensitive action such as a wire transfer or data export executes, GrayPass checks whether the expected person, an AI agent or an attacker is acting, using a behavioral signature it calls a Brainprint, applies the company's action policy and returns a signed decision the application can enforce. Developers integrate it with a browser SDK that collects evidence, a backend decision API and a Node SDK that verifies the approved request; a sandbox, console, webhooks and signed proofs are documented. Founded by Arav Mathur (CEO) and Aditya Ranjan (COO).
image: https://graypass.com/social/graypass.jpg
json_schemas:
- name: AssuranceProfile
  property_count: 15
  slug: graypass-assurance-profile
- name: AuthorizationTrace
  property_count: 28
  slug: graypass-authorization-trace
- name: AuthorizeRequest
  property_count: 11
  slug: graypass-authorize-request
- name: AuthorizeResponse
  property_count: 16
  slug: graypass-authorize-response
- name: PolicyVersion
  property_count: 13
  slug: graypass-policy-version
- name: ProtectedAction
  property_count: 15
  slug: graypass-protected-action
jsonld:
- class_count: 55
  name: Graypass Context
  property_count: 158
  slug: graypass-context
layout: provider
modified: '2026-12-16'
name: GrayPass
nav: Providers
network: true
overview: 'GrayPass publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: Canonical API and Public API. Tagged areas include Company, Security, Fraud Prevention, Behavioral Biometrics, and AI Agents.


  The GrayPass catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GrayPass'' developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, quickstart, signup flow, and 34 more developer resources.'
plans:
- name: GrayPass Plans Pricing
  plan_count: 4
  slug: graypass-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: GrayPass Rate Limits
  slug: graypass-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: GrayPass API Rules
  rule_count: 56
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 12
  slug: graypass-rules
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.47
      facet: regulatory
      mean: 17.9
      score: 21.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.53
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -2.3
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 65.2
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 21.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: GrayPass Authentication
  slug: graypass-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: GrayPass Domain Security
  slug: graypass-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: graypass-authorize-protected-action
  slug: graypass-authorize-protected-action
  url: https://artifacts.apis.io/graypass/skills/graypass-authorize-protected-action.md
- name: graypass-enroll-subject
  slug: graypass-enroll-subject
  url: https://artifacts.apis.io/graypass/skills/graypass-enroll-subject.md
- name: graypass-shadow-evaluation
  slug: graypass-shadow-evaluation
  url: https://artifacts.apis.io/graypass/skills/graypass-shadow-evaluation.md
slug: graypass
tags:
- Company
- Security
- Fraud Prevention
- Behavioral Biometrics
- AI Agents
- Identity
- Authorization
website: https://graypass.com/
---
