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
    consent_identity: signal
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Knossot Agentic Access
  operation_count: 8
  slug: knossot-org-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.knossot.org
  baseurl_source: declared
  description: The Credits API from Knossot — 2 operation(s) for credits.
  name: Knossot Credits API
  slug: knossot-org-credits-api
- baseURL: https://api.knossot.org
  baseurl_source: declared
  description: The Keys API from Knossot — 2 operation(s) for keys.
  name: Knossot Keys API
  slug: knossot-org-keys-api
- baseURL: https://api.knossot.org
  baseurl_source: declared
  description: The Knossot Agent API API from Knossot — 1 operation(s) for knossot agent api.
  name: Knossot Knossot Agent API
  slug: knossot-org-knossot-agent-api-api
- baseURL: https://api.knossot.org
  baseurl_source: declared
  description: The Recommendations API from Knossot — 1 operation(s) for recommendations.
  name: Knossot Recommendations API
  slug: knossot-org-recommendations-api
- baseURL: https://api.knossot.org
  baseurl_source: declared
  description: The Regions API from Knossot — 1 operation(s) for regions.
  name: Knossot Regions API
  slug: knossot-org-regions-api
- baseURL: https://api.knossot.org
  baseurl_source: declared
  description: The Usage API from Knossot — 1 operation(s) for usage.
  name: Knossot Usage API
  slug: knossot-org-usage-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/knossot-org/agentic-access/knossot-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/knossot-org-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/knossot-org/rules/knossot-org-rules.yml
  title: ''
  type: Spectral
  url: rules/knossot-org-rules.yml
- group: design
  href: https://artifacts.apis.io/knossot-org/json-ld/knossot-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/knossot-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/knossot-org/vocabulary/knossot-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/knossot-org-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/knossot-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/knossot-org/data-model/knossot-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/knossot-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/knossot-org/conventions/knossot-org-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/knossot-org-conventions.yml
- group: design
  href: https://artifacts.apis.io/knossot-org/conventions/knossot-org-conventions.yml
  title: ''
  type: Conventions
  url: conventions/knossot-org-conventions.yml
- group: design
  href: https://artifacts.apis.io/knossot-org/errors/knossot-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/knossot-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/knossot-org/conformance/knossot-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/knossot-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/knossot-org/llms/knossot-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/knossot-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/knossot-org/well-known/knossot-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/knossot-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/knossot-org/hosts/knossot-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/knossot-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/knossot-org/vendors/knossot-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/knossot-org-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://knossot.org/event/registering-the-rift-stoffwechsel-in-mar-0d5zjn3/?region=nyc
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.knossot.org`
- group: docs
  title: ''
  type: APIReference
  url: https://knossot.org/developers/reference
- group: auth
  href: https://artifacts.apis.io/knossot-org/authentication/knossot-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/knossot-org-authentication.yml
- group: auth
  href: https://artifacts.apis.io/knossot-org/security/knossot-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/knossot-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://knossot.org/
- group: company
  title: ''
  type: About
  url: https://knossot.org/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://knossot.org/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://knossot.org/terms
created: '2026-11-13'
description: Knossot is a community calendar serving the Hudson Valley, Crossings, Philadelphia, and New York City, aggregating events from venues, libraries, universities, congregations, and local organizations. Its mission is to gather people in shared spaces, offering a non‑commercial, privacy‑focused platform without ads, promoted events, or data sales. The calendar is open‑licensed, featuring artworks from museum collections, and aims to foster public life as a birthright.
image: https://knossot.org/assets/og/og-default.png
json_schemas:
- name: CheckoutStarted
  property_count: 6
  slug: knossot-org-checkout-started
- name: Index
  property_count: 8
  slug: knossot-org-index
- name: RecommendationRequest
  property_count: 8
  slug: knossot-org-recommendation-request
- name: RecommendationResponse
  property_count: 3
  slug: knossot-org-recommendation-response
- name: Regions
  property_count: 4
  slug: knossot-org-regions
- name: Usage
  property_count: 2
  slug: knossot-org-usage
jsonld:
- class_count: 15
  name: Knossot Org Context
  property_count: 60
  slug: knossot-org-context
layout: provider
modified: '2026-11-13'
name: Knossot
nav: Providers
network: true
overview: 'Knossot publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Credits API, Keys API, Knossot Agent API, and 3 more. Tagged areas include Community, Event, Calendar, Hudson Valley, and Non-commercial.


  The Knossot catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Knossot''s developer surface includes signup flow, API reference, authentication, and 20 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Knossot API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: knossot-org-rules
score:
  band: thin
  composite: 36.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.58
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 68.6
    developer_ergonomics: 25.0
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.6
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/knossot-org/knossot-org-2026-12-08T223124.png
security:
- kind: authentication
  name: Knossot Authentication
  slug: knossot-org-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Knossot Domain Security
  slug: knossot-org-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: knossot-org-claim-device-key
  slug: knossot-org-claim-device-key
  url: https://artifacts.apis.io/knossot-org/skills/knossot-org-claim-device-key.md
slug: knossot-org
tags:
- Community
- Event
- Calendar
- Hudson Valley
- Non-commercial
website: https://knossot.org/
---
