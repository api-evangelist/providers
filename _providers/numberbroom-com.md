---
access_model:
  confidence: medium
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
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
    consent_identity: signal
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
    openapi_examples: false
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
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: NumberBroom Agentic Access
  operation_count: 5
  slug: numberbroom-com-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 1
apis:
- baseURL: https://numberbroom.com/api
  baseurl_source: declared
  description: The Credits API from NumberBroom — 2 operation(s) for credits.
  name: NumberBroom Credits API
  slug: numberbroom-com-credits-api
- baseURL: https://numberbroom.com/api
  baseurl_source: declared
  description: The Lists API from NumberBroom — 2 operation(s) for lists.
  name: NumberBroom Lists API
  slug: numberbroom-com-lists-api
- baseURL: https://numberbroom.com/api
  baseurl_source: declared
  description: The Verify API from NumberBroom — 1 operation(s) for verify.
  name: NumberBroom Verify API
  slug: numberbroom-com-verify-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/numberbroom-com/agentic-access/numberbroom-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/numberbroom-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/numberbroom-com/plans/numberbroom-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/numberbroom-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/numberbroom-com/rules/numberbroom-com-rules.yml
  title: ''
  type: Spectral
  url: rules/numberbroom-com-rules.yml
- group: design
  href: https://artifacts.apis.io/numberbroom-com/json-ld/numberbroom-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/numberbroom-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/numberbroom-com/vocabulary/numberbroom-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/numberbroom-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/numberbroom-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/numberbroom-com/data-model/numberbroom-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/numberbroom-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/numberbroom-com/authentication/numberbroom-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/numberbroom-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/numberbroom-com/errors/numberbroom-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/numberbroom-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/numberbroom-com/conformance/numberbroom-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/numberbroom-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/numberbroom-com/llms/numberbroom-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/numberbroom-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/numberbroom-com/well-known/numberbroom-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/numberbroom-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/numberbroom-com/hosts/numberbroom-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/numberbroom-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/numberbroom-com/vendors/numberbroom-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/numberbroom-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://numberbroom.com/news
- group: start
  title: ''
  type: Login
  url: https://numberbroom.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://numberbroom.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/numberbroom-com/security/numberbroom-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/numberbroom-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://numberbroom.com/
- group: docs
  title: ''
  type: Documentation
  url: https://numberbroom.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://numberbroom.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://numberbroom.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://numberbroom.com/privacy
created: '2026-11-19'
description: NumberBroom provides a simple phone list scrubbing service that validates carrier information and performs TCPA litigator checks on CSV, TSV, Excel, or PDF lists. Users can preview 20 rows for free and then pay $0.20 per number with no subscription or minimum contract. The service targets real‑estate, insurance, and solar sales teams needing clean contact data, offering a straightforward web interface and API for bulk processing.
image: https://numberbroom.com/og-image.jpg
jsonld:
- class_count: 1
  name: Numberbroom Com Context
  property_count: 2
  slug: numberbroom-com-context
layout: provider
modified: '2026-11-19'
name: NumberBroom
nav: Providers
network: true
overview: 'NumberBroom publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Credits API, Lists API, and Verify API. Tagged areas include Phone, Data, Validation, Scrubbing, and Real Estate.


  The NumberBroom catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NumberBroom''s developer surface includes authentication, API reference, documentation, pricing, and 19 more developer resources.'
plans:
- name: NumberBroom Plans Pricing
  plan_count: 3
  slug: numberbroom-com-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: NumberBroom API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: numberbroom-com-rules
score:
  band: developing
  composite: 44.2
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
    base: 43.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.24
  coverage:
    artifact_dirs: 21
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 57.7
    developer_ergonomics: 29.7
    discoverability: 85.7
    operational_transparency: 0.0
  previous_composite: 44.2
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
security:
- kind: authentication
  name: NumberBroom Authentication
  slug: numberbroom-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: NumberBroom Domain Security
  slug: numberbroom-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: numberbroom-com-verify-with-credit-check
  slug: numberbroom-com-verify-with-credit-check
  url: https://artifacts.apis.io/numberbroom-com/skills/numberbroom-com-verify-with-credit-check.md
slug: numberbroom-com
tags:
- Phone
- Data
- Validation
- Scrubbing
- Real Estate
website: https://numberbroom.com/
---
