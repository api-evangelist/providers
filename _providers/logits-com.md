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
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Logits platform providing model training and inference operations.
  name: Logits API
  slug: logits-api
- baseURL: https://api.logits.com
  baseurl_source: declared
  description: Logits API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-10); not the provider's own document.
  name: Logits API
  slug: logits-com-api
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/logits-com/rules/logits-com-rules.yml
  title: ''
  type: Spectral
  url: rules/logits-com-rules.yml
- group: design
  href: https://artifacts.apis.io/logits-com/json-ld/logits-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/logits-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/logits-com/vocabulary/logits-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/logits-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/logits-com/data-model/logits-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/logits-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/logits-com/changelog/logits-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/logits-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/logits-com/security/logits-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/logits-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/logits-com/lifecycle/logits-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/logits-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/logits-com/conformance/logits-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/logits-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/logits-com/llms/logits-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/logits-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/logits-com/well-known/logits-com-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/logits-com-status-security.txt
- group: auth
  href: https://artifacts.apis.io/logits-com/well-known/logits-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/logits-com-security.txt
- group: auth
  href: https://artifacts.apis.io/logits-com/well-known/logits-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/logits-com-app-security.txt
- group: auth
  href: https://artifacts.apis.io/logits-com/well-known/logits-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/logits-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/logits-com/well-known/logits-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/logits-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/logits-com/hosts/logits-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/logits-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/logits-com/vendors/logits-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/logits-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://logits.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.logits.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://logits.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.logits.com/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/logitshq
- group: operate
  title: ''
  type: ChangeLog
  url: https://logits.com/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.logits.com</code
- group: auth
  href: https://artifacts.apis.io/logits-com/security/logits-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/logits-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/logits-com/security/logits-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/logits-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://logits.com
- group: docs
  title: ''
  type: Documentation
  url: https://logits.com/docs
- group: other
  title: ''
  type: Image
  url: https://logits.com/og.png
coverage:
  checked: '2026-12-10'
  detail: Documentation is served as a JavaScript‑rendered site with no machine‑readable OpenAPI or other contract discovered.
  evidence:
  - status: 200
    url: https://logits.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-10'
description: Logits provides a custom-model training platform and high‑throughput inference service, enabling enterprises to train proprietary AI models on their own data and run fast, cost‑effective token‑level inference. The platform emphasizes data privacy, allowing users to keep proprietary datasets in‑house while delivering optimized performance per token, second, and dollar. Logits also offers tools for model monitoring, scaling, and integration into existing workflows, targeting developers and AI teams seeking control over their AI stack.
image: https://logits.com/og.png
json_schemas:
- name: PostV1ChatCompletionsRequest
  property_count: 2
  slug: logits-com-post-v1-chat-completions-request
- name: PostV1ResponsesRequest
  property_count: 5
  slug: logits-com-post-v1-responses-request
- name: PostV1ResponsesResponse
  property_count: 5
  slug: logits-com-post-v1-responses-response
jsonld:
- class_count: 3
  name: Logits Com Context
  property_count: 6
  slug: logits-com-context
layout: provider
modified: '2026-12-10'
name: Logits
nav: Providers
network: true
overview: 'Logits is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Custom Models, and Inference.


  The Logits catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Logits'' developer surface includes changelog, documentation, and 26 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Logits API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: logits-com-rules
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 30.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.39
  coverage:
    artifact_dirs: 18
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.4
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
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Logits Domain Security
  slug: logits-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Logits Vulnerability Disclosure
  slug: logits-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: logits-com
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Custom Models
- Inference
website: https://logits.com
---
