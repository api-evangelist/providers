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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 7
  name: Word Is Bond Agentic Access
  operation_count: 76
  slug: wordis-bond-com-agentic-access
  summary_line: 76 operations · 38 acting · 7 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.wordis-bond.com
  baseurl_source: declared
  description: Issue and revoke wb_live_ API keys.
  name: Word Is Bond API keys API
  slug: wordis-bond-com-api-keys-api
- baseURL: https://api.wordis-bond.com
  baseurl_source: declared
  description: Plans and the authed tenant subscription (source of truth for pricing).
  name: Word Is Bond Billing API
  slug: wordis-bond-com-billing-api
- baseURL: https://api.wordis-bond.com
  baseurl_source: declared
  description: 'Version-control + a regression gate for phone-system flows: import a platform config to diffable code, version it, and block a change that regressed behavior.'
  name: Word Is Bond Flows API
  slug: wordis-bond-com-flows-api
- baseURL: https://api.wordis-bond.com
  baseurl_source: declared
  description: Health and discovery.
  name: Word Is Bond Meta API
  slug: wordis-bond-com-meta-api
- baseURL: https://api.wordis-bond.com
  baseurl_source: declared
  description: 'Voice-agent observability: score LIVE production calls with the same versioned judge that scores tests, track rolling health, and alert on drift. The raw transcript is scored in-flight and never store'
  name: Word Is Bond Monitoring API
  slug: wordis-bond-com-monitoring-api
- baseURL: https://api.wordis-bond.com
  baseurl_source: declared
  description: Prove control of a phone number before testing over PSTN.
  name: Word Is Bond Numbers API
  slug: wordis-bond-com-numbers-api
- baseURL: https://api.wordis-bond.com
  baseurl_source: declared
  description: 'Post-call assertions: after a scored run, verify the business result actually landed.'
  name: Word Is Bond Outcome API
  slug: wordis-bond-com-outcome-api
- baseURL: https://api.wordis-bond.com
  baseurl_source: declared
  description: 'BYOS call recording: tee a scored call to your OWN storage. wordis-bond keeps only a pointer.'
  name: Word Is Bond Recording API
  slug: wordis-bond-com-recording-api
- baseURL: https://api.wordis-bond.com
  baseurl_source: declared
  description: Shareable, tokenized run reports.
  name: Word Is Bond Reports API
  slug: wordis-bond-com-reports-api
- baseURL: https://api.wordis-bond.com
  baseurl_source: declared
  description: Reusable scenarios/personas against a target agent.
  name: Word Is Bond Suites API
  slug: wordis-bond-com-suites-api
- baseURL: https://api.wordis-bond.com
  baseurl_source: declared
  description: Run and score voice-agent tests.
  name: Word Is Bond Testing API
  slug: wordis-bond-com-testing-api
- baseURL: https://api.wordis-bond.com
  baseurl_source: declared
  description: Pass-rate, average score, and regression analytics over runs.
  name: Word Is Bond Trends API
  slug: wordis-bond-com-trends-api
artifact_total: 30
common:
- group: other
  href: https://artifacts.apis.io/wordis-bond-com/capabilities/wordis-bond-com-capability-edges.yml
  title: Word Is Bond Business Capability Map
  type: CapabilityMap
  url: capabilities/wordis-bond-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wordis-bond-com/agentic-access/wordis-bond-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wordis-bond-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/wordis-bond-com/plans/wordis-bond-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wordis-bond-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wordis-bond-com/rules/wordis-bond-com-rules.yml
  title: ''
  type: Spectral
  url: rules/wordis-bond-com-rules.yml
- group: design
  href: https://artifacts.apis.io/wordis-bond-com/json-ld/wordis-bond-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wordis-bond-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/wordis-bond-com/vocabulary/wordis-bond-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wordis-bond-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/wordis-bond-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wordis-bond-com/data-model/wordis-bond-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wordis-bond-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/wordis-bond-com/errors/wordis-bond-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wordis-bond-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wordis-bond-com/conformance/wordis-bond-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wordis-bond-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wordis-bond-com/llms/wordis-bond-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wordis-bond-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/wordis-bond-com/well-known/wordis-bond-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wordis-bond-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/wordis-bond-com/hosts/wordis-bond-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wordis-bond-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wordis-bond-com/vendors/wordis-bond-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wordis-bond-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://wordis-bond.com/help/
- group: auth
  title: ''
  type: Security
  url: https://wordis-bond.com/security/
- group: docs
  title: ''
  type: APIReference
  url: https://wordis-bond.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/wordis-bond-com/authentication/wordis-bond-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wordis-bond-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wordis-bond-com/security/wordis-bond-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wordis-bond-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wordis-bond-com/security/wordis-bond-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wordis-bond-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wordis-bond.com/
- group: docs
  title: ''
  type: Documentation
  url: https://wordis-bond.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://wordis-bond.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.wordis-bond.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api.wordis-bond.com/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://studio.wordis-bond.com/
created: '2026-11-28'
description: Word Is Bond provides testing and QA for voice agents, offering a sandbox environment where synthetic callers can interact with agents and receive detailed scorecards. Users can run free test calls, compare results, and integrate CI pipelines. The platform supports direct transport testing, transcript scoring, and offers paid plans for live phone‑network calls. It aims to help contact‑center and IVR teams ensure reliability and performance of voice agents.
image: https://wordis-bond.com/og-card.png
json_schemas:
- name: FlowIR
  property_count: 7
  slug: wordis-bond-com-flow-ir
- name: Live synthetic call
  property_count: 11
  slug: wordis-bond-com-live-run-request
- name: MonitorInput
  property_count: 11
  slug: wordis-bond-com-monitor-input
- name: OutcomeAssertionInput
  property_count: 10
  slug: wordis-bond-com-outcome-assertion-input
- name: PartnerProgram
  property_count: 6
  slug: wordis-bond-com-partner-program
- name: TestRun
  property_count: 18
  slug: wordis-bond-com-test-run
jsonld:
- class_count: 28
  name: Wordis Bond Com Context
  property_count: 113
  slug: wordis-bond-com-context
layout: provider
modified: '2026-11-28'
name: Word Is Bond
nav: Providers
network: true
overview: 'Word Is Bond publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including API keys API, Billing API, Flows API, and 9 more. Tagged areas include Voice, Testing, QA, Contact Center, and IVR.


  The Word Is Bond catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Word Is Bond''s developer surface includes support, API reference, authentication, documentation, pricing, and 21 more developer resources.'
plans:
- name: Word Is Bond Plans Pricing
  plan_count: 3
  slug: wordis-bond-com-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Word Is Bond API Rules
  rule_count: 65
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 8
  slug: wordis-bond-com-rules
score:
  band: developing
  composite: 48.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.55
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 73.8
    developer_ergonomics: 34.3
    discoverability: 73.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Word Is Bond Authentication
  slug: wordis-bond-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Word Is Bond Domain Security
  slug: wordis-bond-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Word Is Bond Vulnerability Disclosure
  slug: wordis-bond-com-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 5
skills:
- name: wordis-bond-com-create-and-test-flow
  slug: wordis-bond-com-create-and-test-flow
  url: https://artifacts.apis.io/wordis-bond-com/skills/wordis-bond-com-create-and-test-flow.md
- name: wordis-bond-com-manage-outcome-assertions
  slug: wordis-bond-com-manage-outcome-assertions
  url: https://artifacts.apis.io/wordis-bond-com/skills/wordis-bond-com-manage-outcome-assertions.md
- name: wordis-bond-com-manage-recording-targets
  slug: wordis-bond-com-manage-recording-targets
  url: https://artifacts.apis.io/wordis-bond-com/skills/wordis-bond-com-manage-recording-targets.md
- name: wordis-bond-com-monitoring-create-and-ingest
  slug: wordis-bond-com-monitoring-create-and-ingest
  url: https://artifacts.apis.io/wordis-bond-com/skills/wordis-bond-com-monitoring-create-and-ingest.md
- name: wordis-bond-com-verify-number
  slug: wordis-bond-com-verify-number
  url: https://artifacts.apis.io/wordis-bond-com/skills/wordis-bond-com-verify-number.md
slug: wordis-bond-com
tags:
- Voice
- Testing
- QA
- Contact Center
- IVR
website: https://wordis-bond.com/
---
