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
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'SEOFuxx API as documented publicly: 11 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: SEOFuxx API
  slug: seofuxx-com-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/seofuxx-com/rules/seofuxx-com-rules.yml
  title: ''
  type: Spectral
  url: rules/seofuxx-com-rules.yml
- group: design
  href: https://artifacts.apis.io/seofuxx-com/json-ld/seofuxx-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/seofuxx-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/seofuxx-com/vocabulary/seofuxx-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/seofuxx-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/seofuxx-com/data-model/seofuxx-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/seofuxx-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/seofuxx-com/authentication/seofuxx-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/seofuxx-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/seofuxx-com/conformance/seofuxx-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seofuxx-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/seofuxx-com/hosts/seofuxx-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seofuxx-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.seofuxx.com/en/terms
- group: operate
  title: ''
  type: Roadmap
  url: https://www.seofuxx.com/en/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.seofuxx.com/en/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.seofuxx.com/en/press
- group: start
  title: ''
  type: Login
  url: https://www.seofuxx.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/b1tw0rker
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.seofuxx.com/en/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.seofuxx.com/en/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.seofuxx.com/en/wiki/api-v1-quickstart
- group: auth
  href: https://artifacts.apis.io/seofuxx-com/security/seofuxx-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seofuxx-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seofuxx.com/
- group: other
  title: ''
  type: x-coverage
  url: https://www.seofuxx.com/en/documentation
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://www.seofuxx.com/mcp
  - status: 200
    url: https://seofuxx.com/
  reason: partner-login
  state: gated
created: '2026-11-24'
description: SEOFuxx provides AI‑powered SEO analysis and optimization tools for websites, offering features such as keyword analysis, backlink indexing, content auditing, AI visibility dashboards, and automated ad creation. The platform targets startups to enterprises, delivering a full‑stack solution that combines search engine data with large language model insights to improve organic traffic and search rankings.
image: https://www.seofuxx.com/assets/img/900x900.jpg
json_schemas:
- name: PostFilemergerRequest
  property_count: 5
  slug: seofuxx-com-post-filemerger-request
jsonld:
- class_count: 1
  name: Seofuxx Com Context
  property_count: 3
  slug: seofuxx-com-context
layout: provider
modified: '2026-11-24'
name: SEOFuxx
nav: Providers
network: true
overview: 'SEOFuxx is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Artificial Intelligence, Marketing, Analytics, and Software-as-a-Service.


  The SEOFuxx catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SEOFuxx''s developer surface includes authentication, changelog, engineering blog, getting-started guide, and 15 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: SEOFuxx API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: seofuxx-com-rules
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 28.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.34
  coverage:
    artifact_dirs: 18
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 19.7
    developer_ergonomics: 25.6
    discoverability: 58.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.3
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
  name: SEOFuxx Authentication
  slug: seofuxx-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SEOFuxx Domain Security
  slug: seofuxx-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: seofuxx-com
tags:
- SEO
- Artificial Intelligence
- Marketing
- Analytics
- Software-as-a-Service
- Company
website: https://seofuxx.com/
---
