---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
  score: 14.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://get.cedardb.com
  baseurl_source: declared
  description: CedarDB API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-14); not the provider's own document.
  name: CedarDB API
  slug: cedardb-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/cedardb/plans/cedardb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cedardb-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cedardb/rules/cedardb-rules.yml
  title: ''
  type: Spectral
  url: rules/cedardb-rules.yml
- group: design
  href: https://artifacts.apis.io/cedardb/vocabulary/cedardb-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cedardb-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/cedardb/changelog/cedardb-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cedardb-changelog.yml
- group: auth
  href: https://artifacts.apis.io/cedardb/security/cedardb-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cedardb-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/cedardb/conformance/cedardb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cedardb-conformance.yml
- group: auth
  href: https://artifacts.apis.io/cedardb/well-known/cedardb-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cedardb-security.txt
- group: agent
  href: https://artifacts.apis.io/cedardb/well-known/cedardb-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cedardb-well-known.yml
- group: other
  href: https://artifacts.apis.io/cedardb/hosts/cedardb-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cedardb-hosts.yml
- group: auth
  href: https://artifacts.apis.io/cedardb/security/cedardb-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cedardb-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cedardb/security/cedardb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cedardb-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cedardb.com
- group: docs
  title: ''
  type: Documentation
  url: https://cedardb.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://cedardb.com/get-started/
- group: commercial
  title: ''
  type: Pricing
  url: https://cedardb.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://cedardb.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cedardb.com/privacy-policy/
- group: other
  title: ''
  type: Imprint
  url: https://cedardb.com/imprint/
coverage:
  checked: '2026-12-14'
  detail: CedarDB provides documentation pages but no publicly accessible OpenAPI, GraphQL, AsyncAPI, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://cedardb.com/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: CedarDB originated from the Umbra research project at the Technical University of Munich, focusing on high‑performance database engineering for modern hardware. Since 2017 the team has built a PostgreSQL‑compatible engine that runs transactions and analytics together, offered as a fully managed cloud service or self‑hosted solution. CedarDB provides real‑time analytics on live data, agentic AI features, and a flexible licensing model for enterprises and developers.
image: https://cedardb.com/img/opengraph.png
layout: provider
modified: '2026-12-13'
name: CedarDB
nav: Providers
network: true
overview: 'CedarDB is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Database, Cloud, Analytics, and Open Source.


  The CedarDB catalog on APIs.io includes 1 Spectral governance ruleset.


  CedarDB''s developer surface includes changelog, documentation, getting-started guide, pricing, engineering blog, and 13 more developer resources.'
plans:
- name: CedarDB Plans Pricing
  plan_count: 2
  slug: cedardb-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: CedarDB API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: cedardb-rules
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.86
      facet: regulatory
      mean: 15.1
      score: 20.8
      weight: 0.15
    base: 27.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.78
  coverage:
    artifact_dirs: 16
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 23.3
    discoverability: 76.8
    operational_transparency: 23.8
  previous_composite: 28.8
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
    score: 20.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CedarDB Domain Security
  slug: cedardb-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: CedarDB Vulnerability Disclosure
  slug: cedardb-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: cedardb
tags:
- Company
- Database
- Cloud
- Analytics
- Open Source
website: https://cedardb.com
---
