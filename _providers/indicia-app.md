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
  band_gated_from: agent-native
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Indicia Agentic Access
  operation_count: 75
  slug: indicia-app-agentic-access
  summary_line: 75 operations · 11 acting
api_count: 1
apis:
- baseURL: https://api.indicia.app
  baseurl_source: declared
  description: The activity API from Indicia — 2 operation(s) for activity.
  name: Indicia Activity API
  slug: indicia-app-activity-api
- baseURL: https://api.indicia.app
  baseurl_source: declared
  description: The infrastructure API from Indicia — 13 operation(s) for infrastructure.
  name: Indicia Infrastructure API
  slug: indicia-app-infrastructure-api
- baseURL: https://api.indicia.app
  baseurl_source: declared
  description: The intelligence API from Indicia — 26 operation(s) for intelligence.
  name: Indicia Intelligence API
  slug: indicia-app-intelligence-api
- baseURL: https://api.indicia.app
  baseurl_source: declared
  description: The organizations API from Indicia — 6 operation(s) for organizations.
  name: Indicia Organizations API
  slug: indicia-app-organizations-api
- baseURL: https://api.indicia.app
  baseurl_source: declared
  description: The pricing API from Indicia — 1 operation(s) for pricing.
  name: Indicia Pricing API
  slug: indicia-app-pricing-api
- baseURL: https://api.indicia.app
  baseurl_source: declared
  description: The socials API from Indicia — 18 operation(s) for socials.
  name: Indicia Socials API
  slug: indicia-app-socials-api
- baseURL: https://api.indicia.app
  baseurl_source: declared
  description: The tools API from Indicia — 6 operation(s) for tools.
  name: Indicia Tools API
  slug: indicia-app-tools-api
- baseURL: https://api.indicia.app
  baseurl_source: declared
  description: The unified API from Indicia — 1 operation(s) for unified.
  name: Indicia Unified API
  slug: indicia-app-unified-api
- baseURL: https://api.indicia.app
  baseurl_source: declared
  description: The users API from Indicia — 1 operation(s) for users.
  name: Indicia Users API
  slug: indicia-app-users-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/indicia-app/capabilities/indicia-app-capability-edges.yml
  title: Indicia Business Capability Map
  type: CapabilityMap
  url: capabilities/indicia-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/indicia-app/agentic-access/indicia-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/indicia-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/indicia-app/rules/indicia-app-rules.yml
  title: ''
  type: Spectral
  url: rules/indicia-app-rules.yml
- group: design
  href: https://artifacts.apis.io/indicia-app/json-ld/indicia-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/indicia-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/indicia-app/vocabulary/indicia-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/indicia-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/indicia-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/indicia-app/data-model/indicia-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/indicia-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/indicia-app/errors/indicia-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/indicia-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/indicia-app/conformance/indicia-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/indicia-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/indicia-app/well-known/indicia-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/indicia-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/indicia-app/hosts/indicia-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/indicia-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/indicia-app/vendors/indicia-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/indicia-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://indicia.app/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://indicia.app/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.indicia.app
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@indiciaosint/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://indicia.app/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://indicia.app/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/indiciateam
- group: docs
  title: ''
  type: Documentation
  url: https://dev.indicia.app/
- group: auth
  href: https://artifacts.apis.io/indicia-app/authentication/indicia-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/indicia-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/indicia-app/security/indicia-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/indicia-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://indicia.app/
created: '2026-11-12'
description: Indicia provides an OSINT platform that enables users to search people, social accounts, usernames, emails, stealer logs, and breach databases across more than 39 intelligence sources. The service aggregates data from various public and private sources, offering a unified interface for investigative research, with features like Discord and Roblox lookups, facial recognition, and network scanning tools.
image: https://indicia.app/opengraph-image?cd9d14770fe58fca
jsonld:
- class_count: 1
  name: Indicia App Context
  property_count: 2
  slug: indicia-app-context
layout: provider
modified: '2026-11-12'
name: Indicia
nav: Providers
network: true
overview: 'Indicia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Activity API, Infrastructure API, Intelligence API, and 6 more. Tagged areas include OSINT, Investigations, Data Aggregation, Cybersecurity, and Open Source.


  The Indicia catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Indicia''s developer surface includes support, documentation, authentication, and 20 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Indicia API Rules
  rule_count: 53
  severity_counts:
    error: 45
    hint: 0
    info: 3
    warn: 5
  slug: indicia-app-rules
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.42
  coverage:
    artifact_dirs: 20
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 61.2
    developer_ergonomics: 29.5
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 40.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/indicia-app/indicia-app-2026-12-08T220409.png
security:
- kind: authentication
  name: Indicia Authentication
  slug: indicia-app-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Indicia Domain Security
  slug: indicia-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: indicia-app
tags:
- OSINT
- Investigations
- Data Aggregation
- Cybersecurity
- Open Source
website: https://indicia.app/
---
