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
- baseURL: https://api.inkyphishfence.com
  baseurl_source: declared
  description: Inky API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-17); not the provider's own document.
  name: Inky API
  slug: inky-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/inky/rules/inky-rules.yml
  title: ''
  type: Spectral
  url: rules/inky-rules.yml
- group: design
  href: https://artifacts.apis.io/inky/json-ld/inky-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/inky-context.jsonld
- group: design
  href: https://artifacts.apis.io/inky/vocabulary/inky-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/inky-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/inky/data-model/inky-data-model.yml
  title: ''
  type: DataModel
  url: data-model/inky-data-model.yml
- group: operate
  href: https://artifacts.apis.io/inky/changelog/inky-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/inky-changelog.yml
- group: design
  href: https://artifacts.apis.io/inky/conformance/inky-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inky-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inky/llms/inky-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inky-llms.txt
- group: other
  href: https://artifacts.apis.io/inky/hosts/inky-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inky-hosts.yml
- group: other
  href: https://artifacts.apis.io/inky/vendors/inky-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inky-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.inky.com/terms-conditions
- group: operate
  title: ''
  type: Roadmap
  url: https://feedback.inky.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.inky.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.inky.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.inky.com/leadership/
- group: operate
  title: ''
  type: ChangeLog
  url: https://feedback.inky.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.inky.com/en/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.inky.com/articles/2805661-getting-protected-the-nine-setup-steps
- group: docs
  title: ''
  type: Documentation
  url: https://help.inky.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.inkyphishfence.com
- group: auth
  href: https://artifacts.apis.io/inky/security/inky-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inky-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.inky.com/
created: '2026-12-17'
description: INKY delivers GenAI-powered email security solutions for Managed Service Providers, simplifying IT management while protecting businesses from sophisticated phishing and data leak threats. Their Behavioral Email Security Platform blocks threats, prevents data leaks, and coaches users to make smart decisions, offering a comprehensive, AI-driven approach to email protection.
json_schemas:
- name: GetV1TeamsResponse
  property_count: 4
  slug: inky-get-v1-teams-response
jsonld:
- class_count: 1
  name: Inky Context
  property_count: 4
  slug: inky-context
layout: provider
modified: '2026-12-17'
name: Inky
nav: Providers
network: true
overview: 'Inky is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email Security, Artificial Intelligence, MSP, and Phishing Protection.


  The Inky catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Inky''s developer surface includes changelog, engineering blog, getting-started guide, documentation, and 17 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Inky API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: inky-rules
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 15.1
      score: 16.4
      weight: 0.15
    base: 27.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.52
  coverage:
    artifact_dirs: 17
    catalog_earned: 51.2
    catalog_earned_first_party: 0.0
    catalog_gap: 63.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 19.9
    developer_ergonomics: 32.6
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 27.5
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
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Inky Domain Security
  slug: inky-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inky
tags:
- Company
- Email Security
- Artificial Intelligence
- MSP
- Phishing Protection
website: https://www.inky.com/
---
