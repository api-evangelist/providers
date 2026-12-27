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
    agent_card: conformant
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
  score: 24.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: iResolve Agentic Access
  operation_count: 41
  slug: iresolve-io-agentic-access
  summary_line: 41 operations · 2 acting
api_count: 1
apis:
- baseURL: https://app.iresolve.io
  baseurl_source: declared
  description: The Agent API from iResolve — 1 operation(s) for agent.
  name: iResolve Agent API
  slug: iresolve-io-agent-api
- baseURL: https://app.iresolve.io
  baseurl_source: declared
  description: The Codemeta.json API from iResolve — 1 operation(s) for codemeta.json.
  name: iResolve Codemeta.json API
  slug: iresolve-io-codemeta-json-api
- baseURL: https://app.iresolve.io
  baseurl_source: declared
  description: The Feed.json API from iResolve — 1 operation(s) for feed.json.
  name: iResolve Feed.json API
  slug: iresolve-io-feed-json-api
- baseURL: https://app.iresolve.io
  baseurl_source: declared
  description: The Feed.xml API from iResolve — 1 operation(s) for feed.xml.
  name: iResolve Feed.xml API
  slug: iresolve-io-feed-xml-api
- baseURL: https://app.iresolve.io
  baseurl_source: declared
  description: The Integrations API from iResolve — 19 operation(s) for integrations.
  name: iResolve Integrations API
  slug: iresolve-io-integrations-api
- baseURL: https://app.iresolve.io
  baseurl_source: declared
  description: The .well Known API from iResolve — 16 operation(s) for .well known.
  name: iResolve .well Known API
  slug: iresolve-io-well-known-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/iresolve-io/agentic-access/iresolve-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/iresolve-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/iresolve-io/rules/iresolve-io-rules.yml
  title: ''
  type: Spectral
  url: rules/iresolve-io-rules.yml
- group: design
  href: https://artifacts.apis.io/iresolve-io/json-ld/iresolve-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/iresolve-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/iresolve-io/vocabulary/iresolve-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/iresolve-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/iresolve-io/data-model/iresolve-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/iresolve-io-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://app.iresolve.io/privacy
- group: design
  href: https://artifacts.apis.io/iresolve-io/errors/iresolve-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/iresolve-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/iresolve-io/conformance/iresolve-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/iresolve-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/iresolve-io/llms/iresolve-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iresolve-io-llms.txt
- group: other
  href: https://artifacts.apis.io/iresolve-io/a2a/iresolve-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/iresolve-io-a2a.yml
- group: auth
  href: https://artifacts.apis.io/iresolve-io/well-known/iresolve-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/iresolve-io-security.txt
- group: auth
  href: https://artifacts.apis.io/iresolve-io/well-known/iresolve-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/iresolve-io-app-security.txt
- group: agent
  href: https://artifacts.apis.io/iresolve-io/well-known/iresolve-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/iresolve-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/iresolve-io/hosts/iresolve-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iresolve-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/iresolve-io/vendors/iresolve-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iresolve-io-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.iresolve.io/login
- group: auth
  href: https://artifacts.apis.io/iresolve-io/security/iresolve-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/iresolve-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/iresolve-io/security/iresolve-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iresolve-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.iresolve.io
- group: docs
  title: ''
  type: Documentation
  url: https://www.iresolve.io/openapi.json
- group: docs
  title: ''
  type: APIReference
  url: https://www.iresolve.io/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://www.iresolve.io/about
- group: operate
  title: ''
  type: Support
  url: https://www.iresolve.io/resources
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iresolve.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.iresolve.io/terms
created: '2026-11-21'
description: 'iResolve is a company surfaced via the API Evangelist harvest backlog (source: new-submission) and added to the network as a stub for full-pipeline profiling.'
image: https://www.iresolve.io/opengraph-image?745b6b1f9549c2a2
json_schemas:
- name: AlignmentLaunchRequest
  property_count: 3
  slug: iresolve-io-alignment-launch-request
- name: AlignmentLaunchResponse
  property_count: 9
  slug: iresolve-io-alignment-launch-response
- name: CapabilitiesResponse
  property_count: 24
  slug: iresolve-io-capabilities-response
- name: DeliverabilityPostureResponse
  property_count: 13
  slug: iresolve-io-deliverability-posture-response
- name: EcosystemStatusResponse
  property_count: 10
  slug: iresolve-io-ecosystem-status-response
- name: TrustPostureResponse
  property_count: 7
  slug: iresolve-io-trust-posture-response
jsonld:
- class_count: 10
  name: Iresolve Io Context
  property_count: 65
  slug: iresolve-io-context
layout: provider
modified: '2026-11-21'
name: iResolve
nav: Providers
network: true
overview: 'iResolve publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Agent API, Codemeta.json API, Feed.json API, and 3 more. Tagged areas include AI conflict coaching, private conversation rooms, asynchronous alignment, and Dispute Resolution.


  The iResolve catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  iResolve''s developer surface includes documentation, API reference, getting-started guide, support, and 21 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: iResolve API Rules
  rule_count: 45
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 4
  slug: iresolve-io-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.43
  coverage:
    artifact_dirs: 20
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 28.2
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/iresolve-io/iresolve-io-2026-12-08T221254.png
security:
- kind: domain-security
  name: iResolve Domain Security
  slug: iresolve-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: iResolve Vulnerability Disclosure
  slug: iresolve-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: iresolve-io
tags:
- AI conflict coaching
- private conversation rooms
- asynchronous alignment
- Dispute Resolution
website: https://www.iresolve.io
---
