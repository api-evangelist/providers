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
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Analytics API providing visitor tracking and statistics
  name: Hitsteps API
  slug: hitsteps-api
- description: 'Hitsteps API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: Hitsteps API
  slug: hitsteps-com-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/hitsteps-com/rules/hitsteps-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hitsteps-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hitsteps-com/json-ld/hitsteps-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hitsteps-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/hitsteps-com/vocabulary/hitsteps-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hitsteps-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hitsteps-com/data-model/hitsteps-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hitsteps-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/hitsteps-com/changelog/hitsteps-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hitsteps-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/hitsteps-com/authentication/hitsteps-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hitsteps-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/hitsteps-com/conformance/hitsteps-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hitsteps-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hitsteps-com/llms/hitsteps-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hitsteps-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/hitsteps-com/well-known/hitsteps-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hitsteps-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hitsteps-com/hosts/hitsteps-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hitsteps-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/hitsteps-com/packages/hitsteps-com-packages.yml
  title: ''
  type: SDKs
  url: packages/hitsteps-com-packages.yml
- group: build
  href: https://artifacts.apis.io/hitsteps-com/packages/hitsteps-com-packages.yml
  title: ''
  type: Packages
  url: packages/hitsteps-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hitsteps.com/terms.php
- group: start
  title: ''
  type: SignUp
  url: https://www.hitsteps.com/register.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hitsteps.com/privacy.php
- group: company
  title: ''
  type: Blog
  url: https://www.hitsteps.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.hitsteps.com/mac-menubar-setup/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Hitsteps
- group: auth
  href: https://artifacts.apis.io/hitsteps-com/security/hitsteps-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hitsteps-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hitsteps.com/
coverage:
  checked: '2026-11-11'
  detail: API documentation page returns HTML but provides no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://www.hitsteps.com/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: Hitsteps provides real-time web analytics and website statistics, offering live visitor tracking, source attribution, and journey mapping in one place. Their platform includes heatmaps, growth insights, and AI-powered chat on paid plans. Users can start for free and upgrade for advanced features, enabling businesses to understand traffic patterns and improve engagement.
image: https://www.hitsteps.com/responsive/apple.png
json_schemas:
- name: PostApiCallbackActionRequest
  property_count: 2
  slug: hitsteps-com-post-api-callback-action-request
- name: PostApiReportsV2PhpRequest
  property_count: 2
  slug: hitsteps-com-post-api-reports-v2-php-request
jsonld:
- class_count: 2
  name: Hitsteps Com Context
  property_count: 4
  slug: hitsteps-com-context
layout: provider
modified: '2026-11-11'
name: Hitsteps
nav: Providers
network: true
overview: 'Hitsteps is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, Web, Real-Time, Statistics, and Marketing.


  The Hitsteps catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hitsteps'' developer surface includes changelog, authentication, signup flow, engineering blog, getting-started guide, and 15 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Hitsteps API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: hitsteps-com-rules
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 29.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.07
  coverage:
    artifact_dirs: 22
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.1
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
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hitsteps-com/hitsteps-com-2026-12-08T214803.png
security:
- kind: authentication
  name: Hitsteps Authentication
  slug: hitsteps-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Hitsteps Domain Security
  slug: hitsteps-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hitsteps-com
tags:
- Analytics
- Web
- Real-Time
- Statistics
- Marketing
website: https://hitsteps.com/
---
