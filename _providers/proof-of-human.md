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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Proof of Human Agentic Access
  operation_count: 4
  slug: proof-of-human-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://api.poh.org
  baseurl_source: declared
  description: The Sessions API from Proof of Human, for sessions.
  name: Proof of Human Sessions API
  slug: proof-of-human-sessions-api
- baseURL: https://api.poh.org
  baseurl_source: declared
  description: The Tags API from Proof of Human, for tags.
  name: Proof of Human Tags API
  slug: proof-of-human-tags-api
- baseURL: https://api.poh.org
  baseurl_source: declared
  description: The Users API from Proof of Human, for users.
  name: Proof of Human Users API
  slug: proof-of-human-users-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/proof-of-human/agentic-access/proof-of-human-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/proof-of-human-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/proof-of-human/plans/proof-of-human-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/proof-of-human-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/proof-of-human/rules/proof-of-human-rules.yml
  title: ''
  type: Spectral
  url: rules/proof-of-human-rules.yml
- group: design
  href: https://artifacts.apis.io/proof-of-human/json-ld/proof-of-human-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/proof-of-human-context.jsonld
- group: design
  href: https://artifacts.apis.io/proof-of-human/vocabulary/proof-of-human-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/proof-of-human-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/proof-of-human/data-model/proof-of-human-data-model.yml
  title: ''
  type: DataModel
  url: data-model/proof-of-human-data-model.yml
- group: design
  href: https://artifacts.apis.io/proof-of-human/components/proof-of-human-components.yml
  title: ''
  type: Components
  url: components/proof-of-human-components.yml
- group: operate
  href: https://artifacts.apis.io/proof-of-human/changelog/proof-of-human-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/proof-of-human-changelog.yml
- group: design
  href: https://artifacts.apis.io/proof-of-human/conventions/proof-of-human-conventions.yml
  title: ''
  type: Conventions
  url: conventions/proof-of-human-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.poh.org
- group: auth
  href: https://artifacts.apis.io/proof-of-human/security/proof-of-human-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/proof-of-human-trust-center.yml
- group: operate
  href: https://artifacts.apis.io/proof-of-human/lifecycle/proof-of-human-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/proof-of-human-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/proof-of-human/lifecycle/proof-of-human-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/proof-of-human-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/proof-of-human/errors/proof-of-human-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/proof-of-human-problem-types.yml
- group: design
  href: https://artifacts.apis.io/proof-of-human/conformance/proof-of-human-conformance.yml
  title: ''
  type: Conformance
  url: conformance/proof-of-human-conformance.yml
- group: other
  href: https://artifacts.apis.io/proof-of-human/overlays/proof-of-human-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/proof-of-human-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/proof-of-human/llms/proof-of-human-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/proof-of-human-llms.txt
- group: other
  href: https://artifacts.apis.io/proof-of-human/a2a/proof-of-human-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/proof-of-human-a2a.yml
- group: agent
  href: https://artifacts.apis.io/proof-of-human/well-known/proof-of-human-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/proof-of-human-well-known.yml
- group: other
  href: https://artifacts.apis.io/proof-of-human/hosts/proof-of-human-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/proof-of-human-hosts.yml
- group: build
  href: https://artifacts.apis.io/proof-of-human/integrations/proof-of-human-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/proof-of-human-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/proof-of-human/vendors/proof-of-human-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/proof-of-human-vendors.yml
- group: build
  href: https://artifacts.apis.io/proof-of-human/packages/proof-of-human-packages.yml
  title: ''
  type: SDKs
  url: packages/proof-of-human-packages.yml
- group: build
  href: https://artifacts.apis.io/proof-of-human/packages/proof-of-human-packages.yml
  title: ''
  type: Packages
  url: packages/proof-of-human-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.poh.org
- group: auth
  href: https://artifacts.apis.io/proof-of-human/authentication/proof-of-human-authentication.yml
  title: ''
  type: Authentication
  url: authentication/proof-of-human-authentication.yml
- group: auth
  href: https://artifacts.apis.io/proof-of-human/security/proof-of-human-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proof-of-human-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://poh.org
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.poh.org/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://app.poh.org/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://docs.poh.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.poh.org/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.poh.org/api-reference/session-data
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.poh.org/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.poh.org/plans
- group: company
  title: ''
  type: Blog
  url: https://poh.org/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.poh.org
- group: start
  title: ''
  type: Login
  url: https://app.poh.org/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.poh.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.poh.org/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ProofOfHumanPBC
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/proofofhumanpbc
- group: company
  title: ''
  type: Twitter
  url: https://x.com/proofofhuman
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@proofofhumanpbc
created: '2026-12-23'
description: Proof of Human (Proof of Human PBC, San Francisco; backed by Y Combinator) provides invisible, CAPTCHA-free human verification. A one-line JavaScript tracker runs continuous behavioral analysis of typing, mouse, scroll and device signals to score each session for bot, AI-agent and fraud risk in real time, with a dashboard for reviewing sessions and a bearer-authenticated REST API for retrieving session reports, event logs and recent sessions by user or tag. It is used heavily for survey and market-research data quality, with Qualtrics and Decipher integration guides.
image: https://app.poh.org/social-card.png
jsonld:
- class_count: 3
  name: Proof Of Human Context
  property_count: 7
  slug: proof-of-human-context
layout: provider
modified: '2026-12-23'
name: Proof of Human
nav: Providers
network: true
overview: 'Proof of Human publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Sessions API, Tags API, and Users API. Tagged areas include Company, Bot Detection, Fraud Prevention, Human Verification, and Behavioral Biometrics.


  The Proof of Human catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Proof of Human''s developer surface includes changelog, authentication, documentation, getting-started guide, API reference, pricing, engineering blog, and 37 more developer resources.'
plans:
- name: Proof of Human Plans Pricing
  plan_count: 3
  slug: proof-of-human-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Proof of Human Rate Limits
  slug: proof-of-human-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Proof of Human API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: proof-of-human-rules
score:
  band: strong
  composite: 57.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 17.9
      score: 30.7
      weight: 0.15
    base: 55.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.06
  coverage:
    artifact_dirs: 27
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 61.0
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 40.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 30.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Proof of Human Authentication
  slug: proof-of-human-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Proof of Human Domain Security
  slug: proof-of-human-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Proof of Human Trust Center
  slug: proof-of-human-trust-center
  summary_line: SOC 2 Type 1
slug: proof-of-human
tags:
- Company
- Bot Detection
- Fraud Prevention
- Human Verification
- Behavioral Biometrics
- Survey Data Quality
- Security
website: https://poh.org
---
