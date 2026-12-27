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
    auth_clarity: bearer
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
  score: 17.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Agentnoon API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-07); not the provider's own document.
  name: Agentnoon API
  slug: agentnoon-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/agentnoon/capabilities/agentnoon-capability-edges.yml
  title: Agentnoon Business Capability Map
  type: CapabilityMap
  url: capabilities/agentnoon-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/agentnoon/vendors/agentnoon-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentnoon-vendors.yml
- group: design
  href: https://artifacts.apis.io/agentnoon/rules/agentnoon-rules.yml
  title: ''
  type: Spectral
  url: rules/agentnoon-rules.yml
- group: design
  href: https://artifacts.apis.io/agentnoon/vocabulary/agentnoon-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentnoon-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/agentnoon/changelog/agentnoon-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/agentnoon-changelog.yml
- group: design
  href: https://artifacts.apis.io/agentnoon/conformance/agentnoon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentnoon-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentnoon/llms/agentnoon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentnoon-llms.txt
- group: agent
  href: https://artifacts.apis.io/agentnoon/well-known/agentnoon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentnoon-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentnoon/hosts/agentnoon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentnoon-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.agentnoon.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dayforce.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.dayforce.com/resources/help-center
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dayforce.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.dayforce.com/who-we-are/newsroom/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.agentnoon.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.dayforce.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.agentnoon.com/start-here/quick-start-guide
- group: docs
  title: ''
  type: Documentation
  url: https://docs.agentnoon.com/
- group: auth
  href: https://artifacts.apis.io/agentnoon/security/agentnoon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentnoon-domain-security.yml
created: '2026-12-06'
description: Agentnoon is a Y Combinator‑backed startup that provides an AI‑driven platform for automating and orchestrating business workflows. The company focuses on enabling developers to integrate intelligent agents into their applications, offering APIs for task scheduling, data processing, and decision‑making. Though currently a stub in the API Evangelist catalog, Agentnoon aims to expand its ecosystem with robust developer tools, comprehensive documentation, and open‑source SDKs across multiple languages. The platform emphasizes security, scalability, and ease of integration for enterprises and startups alike.
image: https://www.dayforce.com/Ceridian/media/TestMediaLibrary/dayforce-lift.jpg
layout: provider
modified: '2026-12-06'
name: Agentnoon
nav: Providers
network: true
overview: 'Agentnoon is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Automation, Workflows, and Platform.


  The Agentnoon catalog on APIs.io includes 1 Spectral governance ruleset.


  Agentnoon''s developer surface includes changelog, support, engineering blog, getting-started guide, documentation, and 14 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Agentnoon API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: agentnoon-rules
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.69
      facet: regulatory
      mean: 15.1
      score: 19.7
      weight: 0.15
    base: 26.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.69
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 35.6
    contract_quality: 12.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 26.7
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
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agentnoon/agentnoon-2026-12-08T091749.png
security:
- kind: domain-security
  name: Agentnoon Domain Security
  slug: agentnoon-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: agentnoon
tags:
- Company
- Artificial Intelligence
- Automation
- Workflows
- Platform
---
