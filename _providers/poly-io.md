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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Polymorphism Agentic Access
  operation_count: 2
  slug: poly-io-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://api.poly.io
  baseurl_source: declared
  description: The Og API from Polymorphism, for og.
  name: Polymorphism Og API
  slug: poly-io-og-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/poly-io/agentic-access/poly-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/poly-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/poly-io/rules/poly-io-rules.yml
  title: ''
  type: Spectral
  url: rules/poly-io-rules.yml
- group: design
  href: https://artifacts.apis.io/poly-io/json-ld/poly-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/poly-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/poly-io/vocabulary/poly-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/poly-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/poly-io/data-model/poly-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/poly-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/poly-io/changelog/poly-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/poly-io-changelog.yml
- group: auth
  href: https://artifacts.apis.io/poly-io/security/poly-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/poly-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/poly-io/conformance/poly-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/poly-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/poly-io/llms/poly-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/poly-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/poly-io/well-known/poly-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/poly-io-security.txt
- group: auth
  href: https://artifacts.apis.io/poly-io/well-known/poly-io-poly-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/poly-io-poly-security.txt
- group: auth
  href: https://artifacts.apis.io/poly-io/well-known/poly-io-goosey-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/poly-io-goosey-security.txt
- group: auth
  href: https://artifacts.apis.io/poly-io/well-known/poly-io-candor-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/poly-io-candor-security.txt
- group: agent
  href: https://artifacts.apis.io/poly-io/well-known/poly-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/poly-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/poly-io/hosts/poly-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/poly-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/poly-io/vendors/poly-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/poly-io-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.poly.io/changelog/
- group: auth
  href: https://artifacts.apis.io/poly-io/security/poly-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/poly-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/poly-io/security/poly-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/poly-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://poly.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.poly.io/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.poly.io/status/
- group: operate
  title: ''
  type: Support
  url: https://www.poly.io/products/support/
- group: docs
  title: ''
  type: Documentation
  url: https://www.poly.io/writing/
- group: docs
  title: ''
  type: APIReference
  url: https://www.poly.io/social-card-preview/api/openapi.json
created: '2026-12-24'
description: Polymorphism Ltd is a UK‑based enterprise software development firm offering cloud and AI solutions. They operate a labour marketplace providing flexible work with employment protections across the UK, California and Oregon. Their engineering team builds, runs, and modernises platforms such as GoodFlexi, delivering end‑to‑end software that adapts to evolving business needs.
image: https://www.poly.io/images/og-home.png?v=23
json_schemas:
- name: Response
  property_count: 33
  slug: poly-io-response
jsonld:
- class_count: 3
  name: Poly Io Context
  property_count: 41
  slug: poly-io-context
layout: provider
modified: '2026-12-24'
name: Polymorphism
nav: Providers
network: true
overview: 'Polymorphism publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Og API. Tagged areas include Company, Software, Cloud, Artificial Intelligence, and Labour Marketplace.


  The Polymorphism catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Polymorphism''s developer surface includes changelog, support, documentation, API reference, and 21 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Polymorphism API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: poly-io-rules
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    base: 37.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.56
  coverage:
    artifact_dirs: 18
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 43.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.4
    contract_governance: 22.0
    contract_quality: 56.6
    developer_ergonomics: 20.9
    discoverability: 83.9
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Polymorphism Domain Security
  slug: poly-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Polymorphism Vulnerability Disclosure
  slug: poly-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: poly-io
tags:
- Company
- Software
- Cloud
- Artificial Intelligence
- Labour Marketplace
website: https://poly.io/
---
