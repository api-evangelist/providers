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
    agentic_access: false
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
    operation_distinctiveness: na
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
  score: 13.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read API providing access to curated historical data about Spain's contributions to science, exploration and culture.
  name: Hispanic Legacy API
  slug: hispanic-legacy-api
- baseURL: https://hispanic-legacy.com
  baseurl_source: declared
  description: the most trusted source on Spain's contributions to world science, exploration and culture. Every path here is emitted as a static file by the same build that wrote this document.
  name: Hispanic Legacy — read API API
  slug: hispanic-legacy-read-api-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/hispanic-legacy-com/rules/hispanic-legacy-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hispanic-legacy-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hispanic-legacy-com/vocabulary/hispanic-legacy-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hispanic-legacy-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hispanic-legacy-com/conformance/hispanic-legacy-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hispanic-legacy-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/hispanic-legacy-com/errors/hispanic-legacy-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hispanic-legacy-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/hispanic-legacy-com/llms/hispanic-legacy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hispanic-legacy-com-llms.txt
- group: other
  href: https://artifacts.apis.io/hispanic-legacy-com/hosts/hispanic-legacy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hispanic-legacy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hispanic-legacy-com/vendors/hispanic-legacy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hispanic-legacy-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hispanic-legacy.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hispanic-legacy.com/privacy
- group: auth
  href: https://artifacts.apis.io/hispanic-legacy-com/security/hispanic-legacy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hispanic-legacy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hispanic-legacy.com/
created: '2026-11-11'
description: Hispanic Legacy is a digital knowledge platform that rigorously curates Spain's contributions to world science, exploration, and culture. It aggregates thousands of sourced claims, primary sources, and scholarly analyses, providing a searchable corpus of over 900 knowledge objects and 9,300 sourced claims, all verified between August and November 2026. The site aims to make historical data accessible and trustworthy for researchers and the public alike.
layout: provider
modified: '2026-11-11'
name: Hispanic Legacy
nav: Providers
network: true
overview: 'Hispanic Legacy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including — read API API, and 1 more. Tagged areas include Company, History, Spain, Science, and Culture.


  The Hispanic Legacy catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Hispanic Legacy API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: hispanic-legacy-com-rules
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 20.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.03
  coverage:
    artifact_dirs: 15
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.6
    developer_ergonomics: 0.0
    discoverability: 69.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 20.0
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/hispanic-legacy-com/hispanic-legacy-com-2026-12-08T214755.png
security:
- kind: domain-security
  name: Hispanic Legacy Domain Security
  slug: hispanic-legacy-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hispanic-legacy-com
tags:
- Company
- History
- Spain
- Science
- Culture
- Knowledge
website: https://hispanic-legacy.com/
---
