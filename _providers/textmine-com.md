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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: true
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public API V3 for TextMine providing document extraction and automation.
  name: TextMine API
  slug: textmine-api
- baseURL: https://api.textmine.com
  baseurl_source: declared
  description: TextMine API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider's own document.
  name: TextMine API
  slug: textmine-com-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/textmine-com/rules/textmine-com-rules.yml
  title: ''
  type: Spectral
  url: rules/textmine-com-rules.yml
- group: design
  href: https://artifacts.apis.io/textmine-com/json-ld/textmine-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/textmine-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/textmine-com/vocabulary/textmine-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/textmine-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/textmine-com/data-model/textmine-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/textmine-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/textmine-com/conventions/textmine-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/textmine-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/textmine-com/conventions/textmine-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/textmine-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/textmine-com/authentication/textmine-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/textmine-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/textmine-com/conformance/textmine-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/textmine-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/textmine-com/llms/textmine-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/textmine-com-llms.txt
- group: other
  href: https://artifacts.apis.io/textmine-com/a2a/textmine-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/textmine-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/textmine-com/well-known/textmine-com-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/textmine-com-help-security.txt
- group: agent
  href: https://artifacts.apis.io/textmine-com/well-known/textmine-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/textmine-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/textmine-com/hosts/textmine-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/textmine-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/textmine-com/vendors/textmine-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/textmine-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.textmine.com/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.textmine.com
- group: company
  title: ''
  type: Newsroom
  url: https://textmine.com/content/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.textmine.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.textmine.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/textmine-com/security/textmine-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/textmine-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://textmine.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.textmine.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.textmine.com
- group: company
  title: ''
  type: Blog
  url: https://textmine.com/content/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://textmine.com/legal-pages/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://textmine.com/products/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://textmine.com/legal-pages/terms-and-conditions
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://docs.textmine.com/mcp
  - status: 401
    url: https://api.textmine.com/mcp
  - status: 401
    url: https://api.textmine.com/graphql
  - status: 200
    url: https://textmine.com/
  reason: partner-login
  state: gated
created: '2026-11-25'
description: TextMine provides AI‑powered document data extraction and automation for regulated industries. Their platform automates manual extraction of critical business documents, offering traceable context, audit logs, and compliance controls. Serving financial services, legal teams, and procurement, TextMine helps streamline KYC, contract intelligence, and risk advisory workflows with high accuracy and security.
image: https://cdn.prod.website-files.com/658436a79186928d001fb5cb/658e1f8a9b464cf5d5a86d6b_solution-img4.svg
json_schemas:
- name: DeleteV3AlertsAlertidResponse
  property_count: 2
  slug: textmine-com-delete-v3-alerts-alertid-response
- name: DeleteV3VaultsVaultidResponse
  property_count: 2
  slug: textmine-com-delete-v3-vaults-vaultid-response
- name: GetV3TasksResponse
  property_count: 4
  slug: textmine-com-get-v3-tasks-response
- name: PatchV3AlertsAlertidRequest
  property_count: 4
  slug: textmine-com-patch-v3-alerts-alertid-request
- name: PostV3AgentsRequest
  property_count: 5
  slug: textmine-com-post-v3-agents-request
- name: PostV3TasksRequest
  property_count: 11
  slug: textmine-com-post-v3-tasks-request
jsonld:
- class_count: 16
  name: Textmine Com Context
  property_count: 27
  slug: textmine-com-context
layout: provider
modified: '2026-11-25'
name: TextMine
nav: Providers
network: true
overview: 'TextMine is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Document Processing, Financial Services, Compliance, and Automation.


  The TextMine catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TextMine''s developer surface includes authentication, support, changelog, getting-started guide, documentation, engineering blog, and 21 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: TextMine API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: textmine-com-rules
score:
  band: thin
  composite: 37.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    base: 35.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.25
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 48.8
    discoverability: 76.8
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.2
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
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TextMine Authentication
  slug: textmine-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: TextMine Domain Security
  slug: textmine-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: textmine-com
tags:
- Artificial Intelligence
- Document Processing
- Financial Services
- Compliance
- Automation
website: https://textmine.com/
---
