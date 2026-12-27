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
- description: Second Front API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-30); not the provider's own document.
  name: Second Front API
  slug: second-front-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/second-front/rules/second-front-rules.yml
  title: ''
  type: Spectral
  url: rules/second-front-rules.yml
- group: design
  href: https://artifacts.apis.io/second-front/vocabulary/second-front-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/second-front-vocabulary.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.secondfront.com/
- group: design
  href: https://artifacts.apis.io/second-front/conformance/second-front-conformance.yml
  title: ''
  type: Conformance
  url: conformance/second-front-conformance.yml
- group: agent
  href: https://artifacts.apis.io/second-front/llms/second-front-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/second-front-llms.txt
- group: agent
  href: https://artifacts.apis.io/second-front/well-known/second-front-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/second-front-well-known.yml
- group: other
  href: https://artifacts.apis.io/second-front/hosts/second-front-hosts.yml
  title: ''
  type: Hosts
  url: hosts/second-front-hosts.yml
- group: other
  href: https://artifacts.apis.io/second-front/vendors/second-front-vendors.yml
  title: ''
  type: Vendors
  url: vendors/second-front-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.secondfront.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.secondfront.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.secondfront.com/resources/news/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.secondfront.com/v1.0/release-notes/2026
- group: company
  title: ''
  type: Blog
  url: https://www.secondfront.com/resources/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.secondfront.com/getting-started/overview
- group: docs
  title: ''
  type: Documentation
  url: https://docs.secondfront.com/
- group: auth
  href: https://artifacts.apis.io/second-front/security/second-front-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/second-front-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/second-front/security/second-front-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/second-front-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.secondfront.com
coverage:
  checked: '2026-11-30'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://docs.secondfront.com/home
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-30'
description: Second Front provides consulting and services to accelerate DoD Authority to Operate (ATO) and FedRAMP authorization processes for federal agencies and contractors. Their expertise includes security assessment, compliance documentation, and rapid deployment frameworks, helping organizations meet stringent government security standards efficiently.
image: https://www.secondfront.com/wp-content/uploads/2024/11/2F-Open-Graph-Default.jpg
layout: provider
modified: '2026-11-30'
name: Second Front
nav: Providers
network: true
overview: 'Second Front is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consulting, FedRAMP, DoD, and Security.


  The Second Front catalog on APIs.io includes 1 Spectral governance ruleset.


  Second Front''s developer surface includes changelog, engineering blog, getting-started guide, documentation, and 14 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Second Front API Rules
  rule_count: 24
  severity_counts:
    error: 22
    hint: 0
    info: 1
    warn: 1
  slug: second-front-rules
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.9
      facet: regulatory
      mean: 15.1
      score: 21.1
      weight: 0.15
    base: 26.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.94
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 35.6
    contract_quality: 10.7
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 26.9
  provenance:
    conformance: first-party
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
    score: 21.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Second Front Domain Security
  slug: second-front-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Second Front Trust Center
  slug: second-front-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, FedRAMP, FIPS 140
slug: second-front
tags:
- Company
- Consulting
- FedRAMP
- DoD
- Security
website: https://www.secondfront.com
---
