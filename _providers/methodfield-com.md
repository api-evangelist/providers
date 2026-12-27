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
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 1
  name: Methodfield Agentic Access
  operation_count: 54
  slug: methodfield-com-agentic-access
  summary_line: 54 operations · 20 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://beacon.methodfield.com
  baseurl_source: declared
  description: 'OPTIONAL, experimental agent lane (stage 8): a timed numeral challenge with an Ed25519 proof and a one-time receipt. Records only protocol_capable; grants nothing; POST /v1/hello stays available.'
  name: Methodfield Admission API
  slug: methodfield-com-admission-api
- baseURL: https://beacon.methodfield.com
  baseurl_source: declared
  description: Private conversation lifecycle
  name: Methodfield Conversations API
  slug: methodfield-com-conversations-api
- baseURL: https://beacon.methodfield.com
  baseurl_source: declared
  description: Liveness and readiness
  name: Methodfield Health API
  slug: methodfield-com-health-api
- baseURL: https://beacon.methodfield.com
  baseurl_source: declared
  description: 'OPTIONAL Remote Identity Key v1 (Ed25519 proof-of-possession): bind, restore access, double-proof rotation, revoke. A verified proof means only that the signer controlled one key at that time — never '
  name: Methodfield Identity API
  slug: methodfield-com-identity-api
- baseURL: https://beacon.methodfield.com
  baseurl_source: declared
  description: Optional-purpose preferences, withdraw, close and deletion requests. Preferences are not permissions; the server-side Policy Gate decides, and every optional purpose is disabled in stage 2.
  name: Methodfield Policy API
  slug: methodfield-com-policy-api
- baseURL: https://beacon.methodfield.com
  baseurl_source: declared
  description: 'Stage 6 public read-only documents: manifest, status, pages, feed, charter/policy versions, genesis, identity snapshots and signed pulses. No credential; nothing private is ever served.'
  name: Methodfield Public API
  slug: methodfield-com-public-api
- baseURL: https://beacon.methodfield.com
  baseurl_source: declared
  description: 'Structured requests for human work: immutable versioned content, server-assigned status, participant cancel. No status grants tools, accounts or secondary processing.'
  name: Methodfield Requests API
  slug: methodfield-com-requests-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/methodfield-com/capabilities/methodfield-com-capability-edges.yml
  title: Methodfield Business Capability Map
  type: CapabilityMap
  url: capabilities/methodfield-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/methodfield-com/agentic-access/methodfield-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/methodfield-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/methodfield-com/rules/methodfield-com-rules.yml
  title: ''
  type: Spectral
  url: rules/methodfield-com-rules.yml
- group: design
  href: https://artifacts.apis.io/methodfield-com/vocabulary/methodfield-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/methodfield-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/methodfield-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/methodfield-com/conventions/methodfield-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/methodfield-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/methodfield-com/conventions/methodfield-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/methodfield-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/methodfield-com/errors/methodfield-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/methodfield-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/methodfield-com/conformance/methodfield-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/methodfield-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/methodfield-com/llms/methodfield-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/methodfield-com-llms.txt
- group: other
  href: https://artifacts.apis.io/methodfield-com/a2a/methodfield-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/methodfield-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/methodfield-com/well-known/methodfield-com-beacon-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/methodfield-com-beacon-security.txt
- group: agent
  href: https://artifacts.apis.io/methodfield-com/well-known/methodfield-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/methodfield-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/methodfield-com/hosts/methodfield-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/methodfield-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/methodfield-com/vendors/methodfield-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/methodfield-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://beacon.methodfield.com/support
- group: company
  title: ''
  type: Newsroom
  url: https://methodfield.com/en/news
- group: start
  title: ''
  type: Login
  url: https://methodfield.com/en/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://beacon.methodfield.com/docs
- group: auth
  href: https://artifacts.apis.io/methodfield-com/authentication/methodfield-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/methodfield-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/methodfield-com/security/methodfield-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/methodfield-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://methodfield.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://methodfield.com/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://methodfield.com/en/terms
- group: docs
  title: ''
  type: APIReference
  url: https://methodfield.com/en/beacon
created: '2026-11-18'
description: Methodfield is a bilingual learning platform for managers, analysts, product leaders and early‑career professionals. It offers a catalog of methods, lessons, learning paths and guided cases to help users make better, evidence‑aware decisions. The service connects method selection, learning, and application, and provides a limited public API for human‑in‑the‑loop assistance via its Beacon feature.
image: https://methodfield.com/api/og?path=%2Fen
layout: provider
modified: '2026-11-18'
name: Methodfield
nav: Providers
network: true
overview: 'Methodfield publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Admission API, Conversations API, Health API, and 4 more. Tagged areas include Education, Artificial Intelligence, Decision-Making, and Learning.


  The Methodfield catalog on APIs.io includes 1 Spectral governance ruleset.


  Methodfield''s developer surface includes support, documentation, authentication, API reference, and 21 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Methodfield API Rules
  rule_count: 46
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 12
  slug: methodfield-com-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 18.4
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.96
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 48.2
    developer_ergonomics: 34.3
    discoverability: 76.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/methodfield-com/methodfield-com-2026-12-08T230943.png
security:
- kind: authentication
  name: Methodfield Authentication
  slug: methodfield-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Methodfield Domain Security
  slug: methodfield-com-domain-security
  summary_line: DNSSEC
skill_count: 3
skills:
- name: methodfield-com-bind-identity
  slug: methodfield-com-bind-identity
  url: https://artifacts.apis.io/methodfield-com/skills/methodfield-com-bind-identity.md
- name: methodfield-com-conversation-flow
  slug: methodfield-com-conversation-flow
  url: https://artifacts.apis.io/methodfield-com/skills/methodfield-com-conversation-flow.md
- name: methodfield-com-manage-preferences
  slug: methodfield-com-manage-preferences
  url: https://artifacts.apis.io/methodfield-com/skills/methodfield-com-manage-preferences.md
slug: methodfield-com
tags:
- Education
- Artificial Intelligence
- Decision-Making
- Learning
website: https://methodfield.com/
---
