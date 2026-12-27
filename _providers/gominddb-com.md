---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Gomind API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: Gomind API
  slug: gominddb-com-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/gominddb-com/plans/gominddb-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gominddb-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gominddb-com/rules/gominddb-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gominddb-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gominddb-com/vocabulary/gominddb-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gominddb-com-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/gominddb-com/authentication/gominddb-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gominddb-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/gominddb-com/conformance/gominddb-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gominddb-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gominddb-com/llms/gominddb-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gominddb-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/gominddb-com/well-known/gominddb-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gominddb-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gominddb-com/hosts/gominddb-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gominddb-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gominddb-com/vendors/gominddb-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gominddb-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gominddb.ai/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gominddb.ai/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://gominddb.ai/en/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://gominddb.ai/en/docs
- group: company
  title: ''
  type: Blog
  url: https://gominddb.ai/en/blog
- group: docs
  title: ''
  type: APIReference
  url: https://gominddb.ai/en/docs/reference/feed
- group: start
  title: ''
  type: GettingStarted
  url: https://gominddb.ai/en/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/gominddb-com/security/gominddb-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gominddb-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gominddb.ai/
coverage:
  checked: '2026-11-10'
  detail: No OpenAPI or other machine-readable contract found; attempts to fetch common spec URLs returned 404.
  evidence:
  - status: 404
    url: https://api.gominddb.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Gomind provides a collaborative AI‑augmented memory platform that lets teams capture, organize, and retrieve shared knowledge. Users can connect people and their own AIs to a central context, save decisions, lessons, and define access per individual. The service emphasizes secure, searchable memory for enhanced teamwork and AI integration.
image: https://gominddb.ai/logos/gomind-2026/white-on-black.png
layout: provider
modified: '2026-11-10'
name: Gomind
nav: Providers
network: true
overview: 'Gomind is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Collaboration, Knowledge Management, and Teamwork.


  The Gomind catalog on APIs.io includes 1 Spectral governance ruleset.


  Gomind''s developer surface includes authentication, pricing, documentation, engineering blog, API reference, getting-started guide, and 12 more developer resources.'
plans:
- name: Gomind Plans Pricing
  plan_count: 3
  slug: gominddb-com-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Gomind API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: gominddb-com-rules
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 30.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.53
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 12.0
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gominddb-com/gominddb-com-2026-12-08T212837.png
security:
- kind: authentication
  name: Gomind Authentication
  slug: gominddb-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Gomind Domain Security
  slug: gominddb-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gominddb-com
tags:
- Company
- Artificial Intelligence
- Collaboration
- Knowledge Management
- Teamwork
website: https://gominddb.ai/
---
