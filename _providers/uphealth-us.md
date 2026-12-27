---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Uphealth Agentic Access
  operation_count: 6
  slug: uphealth-us-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.uphealth.us/v1/signal
  baseurl_source: declared
  description: Describe-only metadata for the Discovery sandbox corpus.
  name: Uphealth Sandbox API
  slug: uphealth-us-sandbox-api
- baseURL: https://api.uphealth.us/v1/signal
  baseurl_source: declared
  description: Create, read, and advance patient sequences.
  name: Uphealth Streams API
  slug: uphealth-us-streams-api
- baseURL: https://api.uphealth.us/v1/signal
  baseurl_source: declared
  description: Describe-only catalog of the live stream templates and their contracts.
  name: Uphealth Templates API
  slug: uphealth-us-templates-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/uphealth-us/agentic-access/uphealth-us-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/uphealth-us-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/uphealth-us/rules/uphealth-us-rules.yml
  title: ''
  type: Spectral
  url: rules/uphealth-us-rules.yml
- group: design
  href: https://artifacts.apis.io/uphealth-us/json-ld/uphealth-us-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/uphealth-us-context.jsonld
- group: design
  href: https://artifacts.apis.io/uphealth-us/vocabulary/uphealth-us-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/uphealth-us-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/uphealth-us/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/uphealth-us/data-model/uphealth-us-data-model.yml
  title: ''
  type: DataModel
  url: data-model/uphealth-us-data-model.yml
- group: design
  href: https://artifacts.apis.io/uphealth-us/conventions/uphealth-us-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/uphealth-us-conventions.yml
- group: design
  href: https://artifacts.apis.io/uphealth-us/conventions/uphealth-us-conventions.yml
  title: ''
  type: Conventions
  url: conventions/uphealth-us-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://uphealth.us/security
- group: auth
  title: ''
  type: Security
  url: https://uphealth.us/security#disclosure
- group: design
  href: https://artifacts.apis.io/uphealth-us/errors/uphealth-us-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/uphealth-us-problem-types.yml
- group: design
  href: https://artifacts.apis.io/uphealth-us/conformance/uphealth-us-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uphealth-us-conformance.yml
- group: agent
  href: https://artifacts.apis.io/uphealth-us/llms/uphealth-us-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uphealth-us-llms.txt
- group: auth
  href: https://artifacts.apis.io/uphealth-us/well-known/uphealth-us-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/uphealth-us-security.txt
- group: agent
  href: https://artifacts.apis.io/uphealth-us/well-known/uphealth-us-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uphealth-us-well-known.yml
- group: other
  href: https://artifacts.apis.io/uphealth-us/hosts/uphealth-us-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uphealth-us-hosts.yml
- group: auth
  href: https://artifacts.apis.io/uphealth-us/authentication/uphealth-us-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uphealth-us-authentication.yml
- group: auth
  href: https://artifacts.apis.io/uphealth-us/security/uphealth-us-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/uphealth-us-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/uphealth-us/security/uphealth-us-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/uphealth-us-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/uphealth-us/security/uphealth-us-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uphealth-us-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uphealth.us/
- group: docs
  title: ''
  type: Documentation
  url: https://uphealth.us/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://uphealth.us/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uphealth.us/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uphealth.us/terms
- group: start
  title: ''
  type: SignUp
  url: https://uphealth.us/signup
created: '2026-11-27'
description: Uphealth provides a health‑messaging platform that delivers short, federally‑sourced health messages to users at the right moment. Founded in 2012, the service curates over 18,000 messages across 31 health areas, leveraging public‑domain US federal sources such as CDC, NIH, and USPSTF. Uphealth’s Signal API lets developers integrate adaptive, audience‑safe messaging into health apps, with built‑in delivery intelligence, privacy‑first design, and compliance with public‑domain content licensing.
image: https://uphealth.us/og-card.png
json_schemas:
- name: CreateStreamRequest
  property_count: 5
  slug: uphealth-us-create-stream-request
- name: CueResult
  property_count: 6
  slug: uphealth-us-cue-result
- name: SandboxTopics
  property_count: 3
  slug: uphealth-us-sandbox-topics
- name: StreamCreated
  property_count: 5
  slug: uphealth-us-stream-created
- name: StreamExhausted
  property_count: 5
  slug: uphealth-us-stream-exhausted
- name: StreamRead
  property_count: 7
  slug: uphealth-us-stream-read
jsonld:
- class_count: 33
  name: Uphealth Us Context
  property_count: 74
  slug: uphealth-us-context
layout: provider
modified: '2026-11-27'
name: Uphealth
nav: Providers
network: true
overview: 'Uphealth publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Sandbox API, Streams API, and Templates API. Tagged areas include Health, Messaging, Federal Data, and Healthcare.


  The Uphealth catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Uphealth''s developer surface includes authentication, documentation, pricing, signup flow, and 22 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Uphealth API Rules
  rule_count: 71
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 7
  slug: uphealth-us-rules
score:
  band: developing
  composite: 46.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.36
      facet: regulatory
      mean: 12.1
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.54
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 76.8
    developer_ergonomics: 22.7
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Uphealth Authentication
  slug: uphealth-us-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Uphealth Domain Security
  slug: uphealth-us-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Uphealth Vulnerability Disclosure
  slug: uphealth-us-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Uphealth Trust Center
  slug: uphealth-us-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 1
skills:
- name: uphealth-us-stream-management
  slug: uphealth-us-stream-management
  url: https://artifacts.apis.io/uphealth-us/skills/uphealth-us-stream-management.md
slug: uphealth-us
tags:
- Health
- Messaging
- Federal Data
- Healthcare
website: https://uphealth.us/
---
