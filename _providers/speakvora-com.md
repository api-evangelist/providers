---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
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
    pagination_ratio: na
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
  score: 22.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Speakvora Agentic Access
  operation_count: 7
  slug: speakvora-com-agentic-access
  summary_line: 7 operations · 5 acting
api_count: 1
apis:
- baseURL: https://speakvora.com/api
  baseurl_source: declared
  description: The Feedback API from Speakvora — 1 operation(s) for feedback.
  name: Speakvora Feedback API
  slug: speakvora-com-feedback-api
- baseURL: https://speakvora.com/api
  baseurl_source: declared
  description: The Listen API from Speakvora — 1 operation(s) for listen.
  name: Speakvora Listen API
  slug: speakvora-com-listen-api
- baseURL: https://speakvora.com/api
  baseurl_source: declared
  description: The Packs API from Speakvora — 1 operation(s) for packs.
  name: Speakvora Packs API
  slug: speakvora-com-packs-api
- baseURL: https://speakvora.com/api
  baseurl_source: declared
  description: The Session API from Speakvora — 1 operation(s) for session.
  name: Speakvora Session API
  slug: speakvora-com-session-api
- baseURL: https://speakvora.com/api
  baseurl_source: declared
  description: The Speak API from Speakvora — 2 operation(s) for speak.
  name: Speakvora Speak API
  slug: speakvora-com-speak-api
- baseURL: https://speakvora.com/api
  baseurl_source: declared
  description: The Voices API from Speakvora — 1 operation(s) for voices.
  name: Speakvora Voices API
  slug: speakvora-com-voices-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/speakvora-com/capabilities/speakvora-com-capability-edges.yml
  title: Speakvora Business Capability Map
  type: CapabilityMap
  url: capabilities/speakvora-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/speakvora-com/agentic-access/speakvora-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/speakvora-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/speakvora-com/plans/speakvora-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/speakvora-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/speakvora-com/rules/speakvora-com-rules.yml
  title: ''
  type: Spectral
  url: rules/speakvora-com-rules.yml
- group: design
  href: https://artifacts.apis.io/speakvora-com/json-ld/speakvora-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/speakvora-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/speakvora-com/vocabulary/speakvora-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/speakvora-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/speakvora-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/speakvora-com/data-model/speakvora-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/speakvora-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/speakvora-com/changelog/speakvora-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/speakvora-com-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://speakvora.com/terms#acceptable-use
- group: auth
  href: https://artifacts.apis.io/speakvora-com/authentication/speakvora-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/speakvora-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/speakvora-com/errors/speakvora-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/speakvora-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/speakvora-com/conformance/speakvora-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/speakvora-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/speakvora-com/llms/speakvora-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/speakvora-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/speakvora-com/well-known/speakvora-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/speakvora-com-security.txt
- group: agent
  href: https://artifacts.apis.io/speakvora-com/well-known/speakvora-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/speakvora-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/speakvora-com/hosts/speakvora-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/speakvora-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/speakvora-com/vendors/speakvora-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/speakvora-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/speakvora-com/packages/speakvora-com-packages.yml
  title: ''
  type: Packages
  url: packages/speakvora-com-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://speakvora.com/status
- group: start
  title: ''
  type: Sandbox
  url: https://speakvora.com/playground
- group: build
  title: ''
  type: SDKs
  url: https://speakvora.com/sdk/speakvora.js
- group: start
  title: ''
  type: DeveloperPortal
  url: https://speakvora.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://speakvora.com/changelog
- group: auth
  href: https://artifacts.apis.io/speakvora-com/security/speakvora-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/speakvora-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/speakvora-com/security/speakvora-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/speakvora-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://speakvora.com/
- group: docs
  title: ''
  type: Documentation
  url: https://speakvora.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://speakvora.com/docs/openapi.yaml
- group: start
  title: ''
  type: GettingStarted
  url: https://speakvora.com/get-started
- group: commercial
  title: ''
  type: Pricing
  url: https://speakvora.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://speakvora.com/get-help
created: '2026-11-25'
description: Speakvora provides AI-powered voice agents that can answer calls, book appointments, and interact via text and speech. Their platform offers a suite of APIs for speech synthesis, speech‑to‑text, voice cloning, and workflow automation across multiple industries. Users can access a free tier with 100,000 characters per month, and pay‑once pricing options without recurring fees. The service includes ready‑made workflows, customizable voice libraries, and integration guides for developers. Speakvora aims to streamline customer communication and automate scheduling through intelligent voice assistants.
image: https://speakvora.com/og.png
json_schemas:
- name: SpeakRequest
  property_count: 9
  slug: speakvora-com-speak-request
- name: SpeakResponse
  property_count: 9
  slug: speakvora-com-speak-response
- name: Voices
  property_count: 1
  slug: speakvora-com-voices
jsonld:
- class_count: 3
  name: Speakvora Com Context
  property_count: 17
  slug: speakvora-com-context
layout: provider
modified: '2026-11-25'
name: Speakvora
nav: Providers
network: true
overview: 'Speakvora publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Feedback API, Listen API, Packs API, and 3 more. Tagged areas include Company, Artificial Intelligence, Voice, Automation, and Scheduling.


  The Speakvora catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Speakvora''s developer surface includes changelog, authentication, sandbox, documentation, API reference, getting-started guide, pricing, and 25 more developer resources.'
plans:
- name: Speakvora Plans Pricing
  plan_count: 8
  slug: speakvora-com-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Speakvora API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: speakvora-com-rules
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.89
  coverage:
    artifact_dirs: 24
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 63.5
    developer_ergonomics: 69.2
    discoverability: 83.9
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Speakvora Authentication
  slug: speakvora-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Speakvora Domain Security
  slug: speakvora-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Speakvora Vulnerability Disclosure
  slug: speakvora-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: speakvora-com-speak-with-feedback
  slug: speakvora-com-speak-with-feedback
  url: https://artifacts.apis.io/speakvora-com/skills/speakvora-com-speak-with-feedback.md
slug: speakvora-com
tags:
- Company
- Artificial Intelligence
- Voice
- Automation
- Scheduling
website: https://speakvora.com/
---
