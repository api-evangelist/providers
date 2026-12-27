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
- baseURL: https://api.getdevboard.app
  baseurl_source: declared
  description: 'App Tube d.o.o. API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: App Tube d.o.o. API
  slug: getdevboard-app-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/getdevboard-app/rules/getdevboard-app-rules.yml
  title: ''
  type: Spectral
  url: rules/getdevboard-app-rules.yml
- group: design
  href: https://artifacts.apis.io/getdevboard-app/json-ld/getdevboard-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getdevboard-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/getdevboard-app/vocabulary/getdevboard-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getdevboard-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getdevboard-app/data-model/getdevboard-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getdevboard-app-data-model.yml
- group: operate
  href: https://artifacts.apis.io/getdevboard-app/changelog/getdevboard-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getdevboard-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/getdevboard-app/conformance/getdevboard-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getdevboard-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getdevboard-app/llms/getdevboard-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getdevboard-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/getdevboard-app/well-known/getdevboard-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getdevboard-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/getdevboard-app/hosts/getdevboard-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getdevboard-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/getdevboard-app/vendors/getdevboard-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getdevboard-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getdevboard.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getdevboard.app/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://getdevboard.app/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://getdevboard.app/changelog
- group: company
  title: ''
  type: Blog
  url: https://getdevboard.app/blog
- group: auth
  href: https://artifacts.apis.io/getdevboard-app/security/getdevboard-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getdevboard-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getdevboard.app/
coverage:
  checked: '2026-11-09'
  detail: The provider's documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://getdevboard.app/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: App Tube d.o.o. builds devBoard, a simple project tracker for freelancers and small development teams. The app runs on iPhone, Android, and Mac, offering boards, epics, releases, tags, comments, timers, and an inbox. It stores data in Germany, uses Mailtrap for email, and does not sell data or use it to train models. The service is free during early access, with paid plans announced on the site.
image: https://getdevboard.app/og-image.png
json_schemas:
- name: PostDevV1ItemsKeyStatusRequest
  property_count: 1
  slug: getdevboard-app-post-dev-v1-items-key-status-request
jsonld:
- class_count: 1
  name: Getdevboard App Context
  property_count: 1
  slug: getdevboard-app-context
layout: provider
modified: '2026-11-09'
name: App Tube d.o.o.
nav: Providers
network: true
overview: 'App Tube d.o.o. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Project Management, Mobile App, Small Teams, Open Source, and Productivity.


  The App Tube d.o.o. catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  App Tube d.o.o.''s developer surface includes changelog, documentation, engineering blog, and 14 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: App Tube d.o.o. API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: getdevboard-app-rules
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 22.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.54
  coverage:
    artifact_dirs: 19
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 61.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.5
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
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getdevboard-app/getdevboard-app-2026-12-08T212034.png
security:
- kind: domain-security
  name: App Tube d.o.o. Domain Security
  slug: getdevboard-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: getdevboard-app
tags:
- Project Management
- Mobile App
- Small Teams
- Open Source
- Productivity
website: https://getdevboard.app/
---
