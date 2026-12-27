---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    cli: three_quarters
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Developer API for Puter offering cloud storage, AI services, and other platform features.
  name: Puter API
  slug: puter-api
- baseURL: https://api.puter.com
  baseurl_source: declared
  description: 'Puter Technologies Inc. API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-22); not the provider''s own document.'
  name: Puter Technologies Inc. API
  slug: puter-com-api
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/puter-com/rate-limits/puter-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/puter-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/puter-com/rules/puter-com-rules.yml
  title: ''
  type: Spectral
  url: rules/puter-com-rules.yml
- group: design
  href: https://artifacts.apis.io/puter-com/json-ld/puter-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/puter-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/puter-com/vocabulary/puter-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/puter-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/puter-com/data-model/puter-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/puter-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/puter-com/cli/puter-com-cli.yml
  title: ''
  type: CLI
  url: cli/puter-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/puter-com/authentication/puter-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/puter-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/puter-com/conformance/puter-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/puter-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/puter-com/llms/puter-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/puter-com-llms.txt
- group: other
  href: https://artifacts.apis.io/puter-com/hosts/puter-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/puter-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/puter-com/vendors/puter-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/puter-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.puter.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://developer.puter.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://puter.com/action/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HeyPuter
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.puter.com/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.puter.com/getting-started/index
- group: auth
  href: https://artifacts.apis.io/puter-com/security/puter-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/puter-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://puter.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.puter.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.puter.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://puter.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://puter.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://developer.puter.com/blog
coverage:
  checked: '2026-11-22'
  detail: Documentation is HTML without a machine‑readable OpenAPI/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://docs.puter.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: Puter Technologies Inc. provides a cloud operating system offering a suite of web‑based productivity apps, AI‑powered building tools, and collaborative services. Users can create documents, spreadsheets, presentations, whiteboards, and more, all stored in the cloud with real‑time sync. The platform also includes developer APIs, AI Builder, serverless workers, and extensive storage options, targeting both individual and enterprise users.
image: https://puter.com/homepage-assets/social-card.jpg
json_schemas:
- name: GetChangesResponse
  property_count: 3
  slug: puter-com-get-changes-response
- name: PostPuteraiOpenaiV1ChatCompletionsRequest
  property_count: 2
  slug: puter-com-post-puterai-openai-v1-chat-completions-request
jsonld:
- class_count: 2
  name: Puter Com Context
  property_count: 5
  slug: puter-com-context
layout: provider
modified: '2026-11-22'
name: Puter Technologies Inc.
nav: Providers
network: true
overview: 'Puter Technologies Inc. is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud, Productivity, Collaboration, Artificial Intelligence, and Developers.


  The Puter Technologies Inc. catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Puter Technologies Inc.''s developer surface includes CLI, authentication, support, pricing, changelog, getting-started guide, documentation, and 17 more developer resources.'
random_paper: 4
rate_limits:
- limit_count: 3
  name: Puter Technologies Inc. Rate Limits
  slug: puter-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Puter Technologies Inc. API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: puter-com-rules
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 40.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.33
  coverage:
    artifact_dirs: 22
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 58.1
    discoverability: 73.2
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.3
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
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Puter Technologies Inc. Authentication
  slug: puter-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Puter Technologies Inc. Domain Security
  slug: puter-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: puter-com
tags:
- Cloud
- Productivity
- Collaboration
- Artificial Intelligence
- Developers
website: https://puter.com/
---
