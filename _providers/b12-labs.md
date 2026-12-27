---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: b12 Labs Agentic Access
  operation_count: 12
  slug: b12-labs-agentic-access
  summary_line: 12 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.b12-labs.com
  baseurl_source: declared
  description: The Capabilities API from b12 Labs, for capabilities.
  name: b12 Labs Capabilities API
  slug: b12-labs-capabilities-api
- baseURL: https://api.b12-labs.com
  baseurl_source: declared
  description: The Credits API from b12 Labs, for credits.
  name: b12 Labs Credits API
  slug: b12-labs-credits-api
- baseURL: https://api.b12-labs.com
  baseurl_source: declared
  description: The Health API from b12 Labs, for health.
  name: b12 Labs Health API
  slug: b12-labs-health-api
- baseURL: https://api.b12-labs.com
  baseurl_source: declared
  description: The Ready API from b12 Labs, for ready.
  name: b12 Labs Ready API
  slug: b12-labs-ready-api
- baseURL: https://api.b12-labs.com
  baseurl_source: declared
  description: The Route Searches API from b12 Labs, for route searches.
  name: b12 Labs Route Searches API
  slug: b12-labs-route-searches-api
- baseURL: https://api.b12-labs.com
  baseurl_source: declared
  description: The Synthesis Campaigns API from b12 Labs, for synthesis campaigns.
  name: b12 Labs Synthesis Campaigns API
  slug: b12-labs-synthesis-campaigns-api
- baseURL: https://api.b12-labs.com
  baseurl_source: declared
  description: The Usage API from b12 Labs, for usage.
  name: b12 Labs Usage API
  slug: b12-labs-usage-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/b12-labs/capabilities/b12-labs-capability-edges.yml
  title: b12 Labs Business Capability Map
  type: CapabilityMap
  url: capabilities/b12-labs-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/b12-labs/agentic-access/b12-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/b12-labs-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/b12-labs/rules/b12-labs-rules.yml
  title: ''
  type: Spectral
  url: rules/b12-labs-rules.yml
- group: design
  href: https://artifacts.apis.io/b12-labs/json-ld/b12-labs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/b12-labs-context.jsonld
- group: design
  href: https://artifacts.apis.io/b12-labs/vocabulary/b12-labs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/b12-labs-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/b12-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/b12-labs/data-model/b12-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/b12-labs-data-model.yml
- group: design
  href: https://artifacts.apis.io/b12-labs/conventions/b12-labs-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/b12-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/b12-labs/conventions/b12-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/b12-labs-conventions.yml
- group: auth
  href: https://artifacts.apis.io/b12-labs/security/b12-labs-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/b12-labs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/b12-labs/authentication/b12-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/b12-labs-authentication.yml
- group: design
  href: https://artifacts.apis.io/b12-labs/errors/b12-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/b12-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/b12-labs/conformance/b12-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/b12-labs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/b12-labs/llms/b12-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/b12-labs-llms.txt
- group: auth
  href: https://artifacts.apis.io/b12-labs/well-known/b12-labs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/b12-labs-security.txt
- group: auth
  href: https://artifacts.apis.io/b12-labs/well-known/b12-labs-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/b12-labs-app-security.txt
- group: agent
  href: https://artifacts.apis.io/b12-labs/well-known/b12-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/b12-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/b12-labs/hosts/b12-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/b12-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/b12-labs/vendors/b12-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/b12-labs-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://b12-labs.com/terms
- group: operate
  title: ''
  type: Support
  url: https://b12-labs.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://b12-labs.com/privacy
- group: other
  title: ''
  type: Leadership
  url: https://b12-labs.com/team
- group: docs
  title: ''
  type: Documentation
  url: https://b12-labs.com/docs/cobalt-mcp/
- group: company
  title: ''
  type: Blog
  url: https://b12-labs.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://b12-labs.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/b12-labs/security/b12-labs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/b12-labs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/b12-labs/security/b12-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/b12-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://b12-labs.com/
created: '2026-12-10'
description: b12 Labs provides an AI‑powered chemical synthesis platform that enables scientists to plan complex synthetic routes, design experiments, and automate laboratory workflows. The service combines advanced machine learning with a user‑friendly interface to accelerate drug discovery and materials research, offering tools for reaction prediction, pathway optimization, and data management across the entire lab process.
image: https://b12-labs.com/images/og-image.png
json_schemas:
- name: PublicApiCapabilitiesResponse
  property_count: 5
  slug: b12-labs-public-api-capabilities-response
- name: RouteSearchCreateRequest
  property_count: 18
  slug: b12-labs-route-search-create-request
- name: RouteSearchRoutesResponse
  property_count: 8
  slug: b12-labs-route-search-routes-response
- name: RouteSearchStatusResponse
  property_count: 11
  slug: b12-labs-route-search-status-response
- name: SubmitSynthesisCampaignInput
  property_count: 8
  slug: b12-labs-submit-synthesis-campaign-input
- name: SubmitSynthesisCampaignSuccess
  property_count: 11
  slug: b12-labs-submit-synthesis-campaign-success
jsonld:
- class_count: 32
  name: B12 Labs Context
  property_count: 123
  slug: b12-labs-context
layout: provider
modified: '2026-12-10'
name: b12 Labs
nav: Providers
network: true
overview: 'b12 Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Capabilities API, Credits API, Health API, and 4 more. Tagged areas include Company, Artificial Intelligence, Chemistry, Lab Automation, and Drug Discovery.


  The b12 Labs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  b12 Labs'' developer surface includes authentication, support, documentation, engineering blog, API reference, and 24 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: b12 Labs API Rules
  rule_count: 49
  severity_counts:
    error: 42
    hint: 0
    info: 6
    warn: 1
  slug: b12-labs-rules
score:
  band: developing
  composite: 40.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.29
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 62.5
    developer_ergonomics: 36.6
    discoverability: 85.7
    operational_transparency: 9.5
  previous_composite: 40.3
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: b12 Labs Authentication
  slug: b12-labs-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: b12 Labs Domain Security
  slug: b12-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: b12 Labs Vulnerability Disclosure
  slug: b12-labs-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: b12-labs-submit-and-retrieve-route-search
  slug: b12-labs-submit-and-retrieve-route-search
  url: https://artifacts.apis.io/b12-labs/skills/b12-labs-submit-and-retrieve-route-search.md
slug: b12-labs
tags:
- Company
- Artificial Intelligence
- Chemistry
- Lab Automation
- Drug Discovery
website: https://b12-labs.com/
---
