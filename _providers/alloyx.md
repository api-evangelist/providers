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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bound
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://business.example.com/usp/v1
  baseurl_source: spec
  description: 'Availability query and optional hold operations. Hold and release endpoints require the business to advertise holds: true in the dev.usp-protocol.services.availability capability.'
  name: AlloyX Availability API
  slug: alloyx-availability-api
- baseURL: https://business.example.com/usp/v1
  baseurl_source: spec
  description: Booking lifecycle operations
  name: AlloyX Bookings API
  slug: alloyx-bookings-api
- baseURL: https://business.example.com/usp/v1
  baseurl_source: spec
  description: The Discovery API from AlloyX — 1 operation(s) for discovery.
  name: AlloyX Discovery API
  slug: alloyx-discovery-api
- baseURL: https://business.example.com/usp/v1
  baseurl_source: spec
  description: Discovery registry operations (optional)
  name: AlloyX Registry API
  slug: alloyx-registry-api
- baseURL: https://business.example.com/usp/v1
  baseurl_source: spec
  description: Service catalog operations
  name: AlloyX Services API
  slug: alloyx-services-api
- baseURL: https://business.example.com/usp/v1
  baseurl_source: spec
  description: The Universal Scheduling Protocol (USP) REST API API from AlloyX — 0 operation(s) for universal scheduling protocol (usp) rest api.
  name: AlloyX Universal Scheduling Protocol (USP) REST API
  slug: alloyx-universal-scheduling-protocol-usp-rest-api-api
- baseURL: https://business.example.com/usp/v1
  baseurl_source: spec
  description: Waitlist management operations
  name: AlloyX Waitlist API
  slug: alloyx-waitlist-api
artifact_total: 11
asyncapis:
- description: ''
  name: Alloyx Webhooks
  slug: alloyx-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.alloyx.com/blog-feed.xml
- group: design
  href: https://artifacts.apis.io/alloyx/rules/alloyx-rules.yml
  title: ''
  type: Spectral
  url: rules/alloyx-rules.yml
- group: design
  href: https://artifacts.apis.io/alloyx/vocabulary/alloyx-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/alloyx-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/alloyx/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/alloyx/asyncapi/alloyx-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/alloyx-webhooks.yml
- group: design
  href: https://artifacts.apis.io/alloyx/conventions/alloyx-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/alloyx-conventions.yml
- group: design
  href: https://artifacts.apis.io/alloyx/conventions/alloyx-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alloyx-conventions.yml
- group: design
  href: https://artifacts.apis.io/alloyx/errors/alloyx-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/alloyx-problem-types.yml
- group: design
  href: https://artifacts.apis.io/alloyx/conformance/alloyx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alloyx-conformance.yml
- group: agent
  href: https://artifacts.apis.io/alloyx/llms/alloyx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alloyx-llms.txt
- group: other
  href: https://artifacts.apis.io/alloyx/hosts/alloyx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alloyx-hosts.yml
- group: other
  href: https://artifacts.apis.io/alloyx/vendors/alloyx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alloyx-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alloyx.com/privacypolicy
- group: auth
  href: https://artifacts.apis.io/alloyx/security/alloyx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alloyx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.alloyx.com/
- group: other
  href: https://artifacts.apis.io/alloyx/privacy/alloyx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alloyx-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  reason: no-developer-program
  state: none
created: '2026-09-24'
description: 'AlloyX is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://static.wixstatic.com/media/4d72bb_4be080e66b164688acc268f19e3b338e~mv2.png/v1/fill/w_580,h_569,al_c/4d72bb_4be080e66b164688acc268f19e3b338e~mv2.png
layout: provider
modified: '2026-10-06'
name: AlloyX
nav: Providers
network: true
overview: 'AlloyX publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Availability API, Bookings API, Discovery API, and 4 more. Tagged areas include Stablecoins, Digital Tokens, Compliance, Blockchain, and Regulated Finance.


  The AlloyX catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: AlloyX API Rules
  rule_count: 16
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 5
  slug: alloyx-rules
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.57
  coverage:
    artifact_dirs: 20
    catalog_earned: 27.8
    catalog_earned_first_party: 0.0
    catalog_gap: 87.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 60.1
    developer_ergonomics: 1.7
    discoverability: 46.4
    operational_transparency: 7.1
  previous_composite: 24.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/alloyx/alloyx-2026-10-11T093703.png
security:
- kind: domain-security
  name: AlloyX Domain Security
  slug: alloyx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: alloyx-availability-reserve
  slug: alloyx-availability-reserve
  url: https://artifacts.apis.io/alloyx/skills/alloyx-availability-reserve.md
slug: alloyx
tags:
- Stablecoins
- Digital Tokens
- Compliance
- Blockchain
- Regulated Finance
website: https://www.alloyx.com/
---
