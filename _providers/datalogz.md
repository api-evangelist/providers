---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Datalogz API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-30); not the provider's own document.
  name: Datalogz API
  slug: datalogz-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/datalogz/rules/datalogz-rules.yml
  title: ''
  type: Spectral
  url: rules/datalogz-rules.yml
- group: design
  href: https://artifacts.apis.io/datalogz/vocabulary/datalogz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/datalogz-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/datalogz/changelog/datalogz-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/datalogz-changelog.yml
- group: auth
  href: https://artifacts.apis.io/datalogz/authentication/datalogz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/datalogz-authentication.yml
- group: design
  href: https://artifacts.apis.io/datalogz/conformance/datalogz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/datalogz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/datalogz/llms/datalogz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datalogz-llms.txt
- group: agent
  href: https://artifacts.apis.io/datalogz/well-known/datalogz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/datalogz-well-known.yml
- group: other
  href: https://artifacts.apis.io/datalogz/hosts/datalogz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datalogz-hosts.yml
- group: other
  href: https://artifacts.apis.io/datalogz/vendors/datalogz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/datalogz-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.datalogz.io/guides/release-notes
- group: company
  title: ''
  type: Blog
  url: https://www.datalogz.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.datalogz.io/guides/organizational-setup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Datalogz
- group: auth
  href: https://artifacts.apis.io/datalogz/security/datalogz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datalogz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.datalogz.io/
- group: docs
  title: ''
  type: Documentation
  url: https://university.datalogz.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.datalogz.io/product
- group: operate
  title: ''
  type: Support
  url: https://www.datalogz.io/faq
- group: operate
  title: ''
  type: StatusPage
  url: https://www.datalogz.io/datalogz-system-status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.datalogz.io/our-privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.datalogz.io/our-eula
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.datalogz.io/mcp
  - status: 200
    url: https://www.datalogz.io/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: partner-login
  state: gated
created: '2026-11-30'
description: Datalogz provides an enterprise decision infrastructure platform that unifies business intelligence, data, and AI workflows. It helps organizations reduce duplication, align metrics, control costs, and improve analytics by offering a trusted, centralized data layer and decision engine. Founded in 2020 and based in New York, Datalogz serves enterprises seeking reliable, scalable data governance and AI integration solutions.
layout: provider
modified: '2026-11-30'
name: Datalogz
nav: Providers
network: true
overview: 'Datalogz is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Analytics, Artificial Intelligence, and Business Intelligence.


  The Datalogz catalog on APIs.io includes 1 Spectral governance ruleset.


  Datalogz''s developer surface includes changelog, authentication, engineering blog, getting-started guide, documentation, support, and 15 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Datalogz API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: datalogz-rules
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 29.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.67
  coverage:
    artifact_dirs: 17
    catalog_earned: 35.8
    catalog_earned_first_party: 0.0
    catalog_gap: 79.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 11.9
    developer_ergonomics: 48.8
    discoverability: 60.7
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.7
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
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Datalogz Authentication
  slug: datalogz-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Datalogz Domain Security
  slug: datalogz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: datalogz
tags:
- Company
- Data
- Analytics
- Artificial Intelligence
- Business Intelligence
website: https://www.datalogz.io/
---
