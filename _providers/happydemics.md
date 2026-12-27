---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://sandbox.happydemics.com
  baseurl_source: declared
  description: Happydemics API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-03); not the provider's own document.
  name: Happydemics API
  slug: happydemics-api
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/happydemics/capabilities/happydemics-capability-edges.yml
  title: Happydemics Business Capability Map
  type: CapabilityMap
  url: capabilities/happydemics-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/happydemics/rules/happydemics-rules.yml
  title: ''
  type: Spectral
  url: rules/happydemics-rules.yml
- group: design
  href: https://artifacts.apis.io/happydemics/vocabulary/happydemics-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/happydemics-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/happydemics/changelog/happydemics-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/happydemics-changelog.yml
- group: auth
  href: https://artifacts.apis.io/happydemics/authentication/happydemics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/happydemics-authentication.yml
- group: design
  href: https://artifacts.apis.io/happydemics/conformance/happydemics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/happydemics-conformance.yml
- group: agent
  href: https://artifacts.apis.io/happydemics/llms/happydemics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/happydemics-llms.txt
- group: agent
  href: https://artifacts.apis.io/happydemics/well-known/happydemics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/happydemics-well-known.yml
- group: other
  href: https://artifacts.apis.io/happydemics/hosts/happydemics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/happydemics-hosts.yml
- group: other
  href: https://artifacts.apis.io/happydemics/vendors/happydemics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/happydemics-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.happydemics.com/
- group: auth
  title: ''
  type: Security
  url: https://support.happydemics.com/security-and-confidentiality/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://happydemics.com/en/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://happydemics.com/en/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://developer.happydemics.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.happydemics.com/api/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/happydemics
- group: auth
  href: https://artifacts.apis.io/happydemics/security/happydemics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/happydemics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://happydemics.com
created: '2026-12-03'
description: Happydemics provides a real‑time brand measurement platform that uses AI‑driven human response data to quantify advertising effectiveness across channels. Founded in 2015, the company helps brands, agencies and platforms understand awareness, intent and other emotional metrics, turning insights into actionable KPI dashboards for media planning and optimization.
image: https://happydemics.com/showroom-resources/banner.png?1795788717
layout: provider
modified: '2026-12-03'
name: Happydemics
nav: Providers
network: true
overview: 'Happydemics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Advertising, Brand Metrics, and Real-Time.


  The Happydemics catalog on APIs.io includes 1 Spectral governance ruleset.


  Happydemics'' developer surface includes changelog, authentication, support, documentation, API reference, and 14 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Happydemics API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: happydemics-rules
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.91
      facet: regulatory
      mean: 15.1
      score: 21.2
      weight: 0.15
    base: 27.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.31
  coverage:
    artifact_dirs: 17
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 32.6
    discoverability: 73.2
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.3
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
    score: 21.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/happydemics/happydemics-2026-12-08T213911.png
security:
- kind: authentication
  name: Happydemics Authentication
  slug: happydemics-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Happydemics Domain Security
  slug: happydemics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: happydemics
tags:
- Company
- Artificial Intelligence
- Advertising
- Brand Metrics
- Real-Time
website: https://happydemics.com
---
