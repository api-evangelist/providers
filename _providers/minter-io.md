---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Minterly social media analytics platform
  name: Minter API
  slug: minter-api
- baseURL: https://api.minter.io
  baseurl_source: declared
  description: 'Minterly Limited API as documented publicly: 97 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: Minterly Limited API
  slug: minter-io-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/minter-io/capabilities/minter-io-capability-edges.yml
  title: Minterly Limited Business Capability Map
  type: CapabilityMap
  url: capabilities/minter-io-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/minter-io/plans/minter-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/minter-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/minter-io/rules/minter-io-rules.yml
  title: ''
  type: Spectral
  url: rules/minter-io-rules.yml
- group: design
  href: https://artifacts.apis.io/minter-io/json-ld/minter-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/minter-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/minter-io/vocabulary/minter-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/minter-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/minter-io/data-model/minter-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/minter-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/minter-io/changelog/minter-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/minter-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/minter-io/conformance/minter-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/minter-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/minter-io/llms/minter-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/minter-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/minter-io/well-known/minter-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/minter-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/minter-io/hosts/minter-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/minter-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/minter-io/vendors/minter-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/minter-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://minter.io/terms
- group: operate
  title: ''
  type: Support
  url: https://minter.io/help
- group: auth
  title: ''
  type: Security
  url: https://minter.io/security
- group: start
  title: ''
  type: SignUp
  url: https://minter.io/signup
- group: docs
  title: ''
  type: Documentation
  url: https://developers.minter.io/
- group: auth
  href: https://artifacts.apis.io/minter-io/security/minter-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/minter-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/minter-io/security/minter-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/minter-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://minter.io/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://minter.io/mcp
  - status: 200
    url: https://minter.io/
  reason: partner-login
  state: gated
created: '2026-11-18'
description: Minterly Limited provides a comprehensive social media analytics platform that aggregates data from Instagram, TikTok, X (formerly Twitter), Threads, Facebook, and LinkedIn. Since 2014, the service offers hashtag tracking, engagement calculators, AI‑driven reporting, and data export capabilities for agencies and businesses. Users can monitor multi‑account performance, generate custom reports, and access AI analyst insights, all through a unified dashboard with a free trial and no credit‑card requirement.
json_schemas:
- name: PostReportsRequest
  property_count: 2
  slug: minter-io-post-reports-request
jsonld:
- class_count: 1
  name: Minter Io Context
  property_count: 2
  slug: minter-io-context
layout: provider
modified: '2026-11-18'
name: Minterly Limited
nav: Providers
network: true
overview: 'Minterly Limited is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social Media, Analytics, Software-as-a-Service, and Marketing.


  The Minterly Limited catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Minterly Limited''s developer surface includes changelog, support, signup flow, documentation, and 16 more developer resources.'
plans:
- name: Minterly Limited Plans Pricing
  plan_count: 3
  slug: minter-io-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Minterly Limited API Rules
  rule_count: 41
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 3
  slug: minter-io-rules
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.14
      facet: regulatory
      mean: 15.1
      score: 29.4
      weight: 0.15
    base: 26.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.03
  coverage:
    artifact_dirs: 19
    catalog_earned: 58.2
    catalog_earned_first_party: 12.0
    catalog_gap: 56.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 20.8
    developer_ergonomics: 4.7
    discoverability: 60.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Minterly Limited Domain Security
  slug: minter-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Minterly Limited Vulnerability Disclosure
  slug: minter-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: minter-io
tags:
- Company
- Social Media
- Analytics
- Software-as-a-Service
- Marketing
website: https://minter.io/
---
