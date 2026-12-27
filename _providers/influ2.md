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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 24.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Influ2 Agentic Access
  operation_count: 10
  slug: influ2-agentic-access
  summary_line: 10 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.influ2.com/v1
  baseurl_source: declared
  description: The campaigns API from Influ2, for campaigns.
  name: Influ2 Campaigns API
  slug: influ2-campaigns-api
- baseURL: https://api.influ2.com/v1
  baseurl_source: declared
  description: The leads API from Influ2, for leads.
  name: Influ2 Leads API
  slug: influ2-leads-api
- baseURL: https://api.influ2.com/v1
  baseurl_source: declared
  description: The spend API from Influ2, for spend.
  name: Influ2 Spend API
  slug: influ2-spend-api
- baseURL: https://api.influ2.com/v1
  baseurl_source: declared
  description: The targets API from Influ2, for targets.
  name: Influ2 Targets API
  slug: influ2-targets-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/influ2/vendors/influ2-vendors.yml
  title: ''
  type: Vendors
  url: vendors/influ2-vendors.yml
- group: agent
  href: https://artifacts.apis.io/influ2/agentic-access/influ2-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/influ2-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/influ2/rules/influ2-rules.yml
  title: ''
  type: Spectral
  url: rules/influ2-rules.yml
- group: design
  href: https://artifacts.apis.io/influ2/vocabulary/influ2-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/influ2-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/influ2/data-model/influ2-data-model.yml
  title: ''
  type: DataModel
  url: data-model/influ2-data-model.yml
- group: design
  href: https://artifacts.apis.io/influ2/errors/influ2-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/influ2-problem-types.yml
- group: design
  href: https://artifacts.apis.io/influ2/conformance/influ2-conformance.yml
  title: ''
  type: Conformance
  url: conformance/influ2-conformance.yml
- group: agent
  href: https://artifacts.apis.io/influ2/llms/influ2-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/influ2-llms.txt
- group: other
  href: https://artifacts.apis.io/influ2/hosts/influ2-hosts.yml
  title: ''
  type: Hosts
  url: hosts/influ2-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.influ2.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.influ2.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.influ2.com/whats-new
- group: company
  title: ''
  type: Blog
  url: https://blog.influ2.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.influ2.com/collections/8396604240-getting_started
- group: docs
  title: ''
  type: Documentation
  url: https://help.influ2.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.influ2.com/docs/index.html
- group: auth
  href: https://artifacts.apis.io/influ2/authentication/influ2-authentication.yml
  title: ''
  type: Authentication
  url: authentication/influ2-authentication.yml
- group: auth
  href: https://artifacts.apis.io/influ2/security/influ2-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/influ2-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.influ2.com/
created: '2026-12-04'
description: Influ2 provides contact-level account‑based marketing (ABM) solutions that help B2B companies reach individual buyers with personalized advertising. By combining intent data, buyer journey insights, and automated campaign orchestration, Influ2 enables marketers to measure and influence revenue outcomes at the person level, rather than the traditional account level. The platform offers tools for cohort building, signal analysis, revenue reporting, and integration with CRM and ad tech stacks, aiming to make ABM more precise and accountable.
image: https://www.influ2.com/__og-image__/static/og.png
layout: provider
modified: '2026-12-04'
name: Influ2
nav: Providers
network: true
overview: 'Influ2 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Campaigns API, Leads API, Spend API, and 1 more. Tagged areas include Account Based Marketing, B2B Advertising, and Revenue Attribution.


  The Influ2 catalog on APIs.io includes 1 Spectral governance ruleset.


  Influ2''s developer surface includes changelog, engineering blog, getting-started guide, documentation, API reference, authentication, and 13 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Influ2 API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: influ2-rules
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.04
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 50.0
    developer_ergonomics: 41.9
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/influ2/influ2-2026-12-08T220503.png
security:
- kind: authentication
  name: Influ2 Authentication
  slug: influ2-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Influ2 Domain Security
  slug: influ2-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: influ2
tags:
- Account Based Marketing
- B2B Advertising
- Revenue Attribution
website: https://www.influ2.com/
---
