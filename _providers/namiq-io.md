---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    openapi_examples: verified
    operation_distinctiveness: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: NamiQ Agentic Access
  operation_count: 1
  slug: namiq-io-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://namiq.io
  baseurl_source: declared
  description: The Lattice API from NamiQ — 1 operation(s) for lattice.
  name: NamiQ Lattice API
  slug: namiq-io-lattice-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/namiq-io/capabilities/namiq-io-capability-edges.yml
  title: NamiQ Business Capability Map
  type: CapabilityMap
  url: capabilities/namiq-io-capability-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://portal.namiq.io/managed-it
- group: docs
  title: ''
  type: APIReference
  url: https://namiq.io/lattice/docs
- group: agent
  href: https://artifacts.apis.io/namiq-io/agentic-access/namiq-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/namiq-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/namiq-io/rules/namiq-io-rules.yml
  title: ''
  type: Spectral
  url: rules/namiq-io-rules.yml
- group: design
  href: https://artifacts.apis.io/namiq-io/json-ld/namiq-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/namiq-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/namiq-io/vocabulary/namiq-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/namiq-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/namiq-io/data-model/namiq-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/namiq-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/namiq-io/errors/namiq-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/namiq-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/namiq-io/conformance/namiq-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/namiq-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/namiq-io/llms/namiq-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/namiq-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/namiq-io/well-known/namiq-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/namiq-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/namiq-io/hosts/namiq-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/namiq-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/namiq-io/vendors/namiq-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/namiq-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://namiq.io/security
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.namiq.io/
- group: auth
  href: https://artifacts.apis.io/namiq-io/security/namiq-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/namiq-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://namiq.io/
- group: operate
  title: ''
  type: Support
  url: https://namiq.io/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://namiq.io/legal/privacy
created: '2026-11-19'
description: NamiQ provides AI‑operated software and IT services, helping small firms build, secure, and run their applications without a large internal team. Their platform offers automated code review, vulnerability triage, AI‑assisted SDLC playbooks, and managed IT services, delivering continuous security and operational oversight. Founded in Austin, Texas, NamiQ combines AI insights with human accountability to reduce technical debt and improve software reliability.
image: https://namiq.io/og-default.png
json_schemas:
- name: AgentKeyRequest
  property_count: 5
  slug: namiq-io-agent-key-request
- name: AgentKeyResponse
  property_count: 11
  slug: namiq-io-agent-key-response
- name: Error
  property_count: 5
  slug: namiq-io-error
jsonld:
- class_count: 3
  name: Namiq Io Context
  property_count: 20
  slug: namiq-io-context
layout: provider
modified: '2026-11-19'
name: NamiQ
nav: Providers
network: true
overview: 'NamiQ publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Lattice API. Tagged areas include Artificial Intelligence, IT Services, Security, Automation, and Small Business.


  The NamiQ catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NamiQ''s developer surface includes getting-started guide, API reference, support, and 17 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: NamiQ API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: namiq-io-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 15.1
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.99
  coverage:
    artifact_dirs: 18
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 68.6
    developer_ergonomics: 32.6
    discoverability: 73.2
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
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: NamiQ Domain Security
  slug: namiq-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: namiq-io
tags:
- Artificial Intelligence
- IT Services
- Security
- Automation
- Small Business
website: https://namiq.io/
---
