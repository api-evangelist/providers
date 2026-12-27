---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Free daily-updated Indian mutual fund NAV data API, unauthenticated.
  name: mfnav.in API
  slug: mfnavin-api
- description: 'mfnav.in API API: 13 operations.'
  name: mfnav.in API API
  slug: mfnav-in-api-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/mfnav-in/rules/mfnav-in-rules.yml
  title: ''
  type: Spectral
  url: rules/mfnav-in-rules.yml
- group: design
  href: https://artifacts.apis.io/mfnav-in/json-ld/mfnav-in-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mfnav-in-context.jsonld
- group: design
  href: https://artifacts.apis.io/mfnav-in/vocabulary/mfnav-in-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mfnav-in-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mfnav-in/data-model/mfnav-in-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mfnav-in-data-model.yml
- group: auth
  href: https://artifacts.apis.io/mfnav-in/security/mfnav-in-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/mfnav-in-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/mfnav-in/errors/mfnav-in-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mfnav-in-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mfnav-in/conformance/mfnav-in-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mfnav-in-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mfnav-in/llms/mfnav-in-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mfnav-in-llms.txt
- group: auth
  href: https://artifacts.apis.io/mfnav-in/well-known/mfnav-in-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mfnav-in-security.txt
- group: agent
  href: https://artifacts.apis.io/mfnav-in/well-known/mfnav-in-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mfnav-in-well-known.yml
- group: other
  href: https://artifacts.apis.io/mfnav-in/hosts/mfnav-in-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mfnav-in-hosts.yml
- group: other
  href: https://artifacts.apis.io/mfnav-in/vendors/mfnav-in-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mfnav-in-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://mfnav.in/llms.txt
- group: auth
  href: https://artifacts.apis.io/mfnav-in/security/mfnav-in-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mfnav-in-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mfnav-in/security/mfnav-in-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mfnav-in-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mfnav.in
- group: docs
  title: ''
  type: Documentation
  url: https://mfnav.in/api-docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mfnav.in/terms
- group: operate
  title: ''
  type: Support
  url: https://mfnav.in/contact
created: '2026-12-21'
description: mfnav.in provides a free, daily‑updated database of Indian mutual fund Net Asset Value (NAV) data sourced from the Association of Mutual Funds in India (AMFI). It tracks all AMFI‑registered schemes back to April 2006, offering searchable access by fund name, scheme code or ISIN, as well as date‑mode queries to retrieve industry‑wide NAVs for any given day. The service is unauthenticated, with no API key or registration required, and the data is licensed for unrestricted personal, research or commercial use.
image: https://mfnav.in/static/og.png
jsonld:
- class_count: 2
  name: Mfnav In Context
  property_count: 6
  slug: mfnav-in-context
layout: provider
modified: '2026-12-21'
name: mfnav.in
nav: Providers
network: true
overview: 'mfnav.in publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Mutual Funds, NAV, India, Finance, and Data.


  The mfnav.in catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  mfnav.in''s developer surface includes API reference, documentation, support, and 16 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: mfnav.in API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: mfnav-in-rules
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 15.1
      score: 23.9
      weight: 0.15
    base: 29.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.83
  coverage:
    artifact_dirs: 17
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 49.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: mfnav.in Domain Security
  slug: mfnav-in-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: mfnav.in Vulnerability Disclosure
  slug: mfnav-in-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mfnav-in
tags:
- Mutual Funds
- NAV
- India
- Finance
- Data
website: https://mfnav.in
---
