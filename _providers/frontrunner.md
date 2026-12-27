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
    cli: quarter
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
    operation_distinctiveness: na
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
  score: 13.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: HTTP API providing access to Frontrunner platform features. Documentation at https://app.usefr.com/docs/api.md. Base URL https://app.usefr.com/api/v1.
  name: Frontrunner HTTP API
  slug: frontrunner-http-api
- baseURL: https://app.usefr.com
  baseurl_source: declared
  description: Frontrunner API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: Frontrunner API
  slug: frontrunner-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/frontrunner/rules/frontrunner-rules.yml
  title: ''
  type: Spectral
  url: rules/frontrunner-rules.yml
- group: design
  href: https://artifacts.apis.io/frontrunner/json-ld/frontrunner-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/frontrunner-context.jsonld
- group: design
  href: https://artifacts.apis.io/frontrunner/vocabulary/frontrunner-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/frontrunner-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/frontrunner/data-model/frontrunner-data-model.yml
  title: ''
  type: DataModel
  url: data-model/frontrunner-data-model.yml
- group: build
  href: https://artifacts.apis.io/frontrunner/cli/frontrunner-cli.yml
  title: ''
  type: CLI
  url: cli/frontrunner-cli.yml
- group: design
  href: https://artifacts.apis.io/frontrunner/conformance/frontrunner-conformance.yml
  title: ''
  type: Conformance
  url: conformance/frontrunner-conformance.yml
- group: agent
  href: https://artifacts.apis.io/frontrunner/llms/frontrunner-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/frontrunner-llms.txt
- group: other
  href: https://artifacts.apis.io/frontrunner/hosts/frontrunner-hosts.yml
  title: ''
  type: Hosts
  url: hosts/frontrunner-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usefr.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usefr.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://dev.usefr.com/
- group: auth
  href: https://artifacts.apis.io/frontrunner/security/frontrunner-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frontrunner-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usefr.com/
created: '2026-12-16'
description: Frontrunner provides AI‑driven go‑to‑market automation tools that help businesses identify buying signals, engage the right prospects, and convert intent into revenue. Their platform combines real‑time data enrichment, predictive analytics, and automated outreach to streamline sales workflows. Founded in 2023 and backed by Y‑Combinator, Frontrunner serves enterprises across SaaS, fintech, and e‑commerce sectors, offering integrations with CRM, marketing, and advertising systems. The service emphasizes privacy‑first data handling and compliance with global regulations, delivering actionable insights through a user‑friendly dashboard and API access.
image: https://usefr.com/images/brand/share.png
json_schemas:
- name: PostApiV1WsCampaignsRequest
  property_count: 9
  slug: frontrunner-post-api-v1-ws-campaigns-request
- name: PostApiV1WsListsListidCrmPushRequest
  property_count: 7
  slug: frontrunner-post-api-v1-ws-lists-listid-crm-push-request
- name: PostApiV1WsListsListidInstantlyVariablesResponse
  property_count: 8
  slug: frontrunner-post-api-v1-ws-lists-listid-instantly-variables-response
- name: PostApiV1WsListsListidPushRequest
  property_count: 4
  slug: frontrunner-post-api-v1-ws-lists-listid-push-request
- name: PostApiV1WsRunsRequest
  property_count: 9
  slug: frontrunner-post-api-v1-ws-runs-request
- name: PutApiV1WsIntegrationsIdCrmFieldsRequest
  property_count: 3
  slug: frontrunner-put-api-v1-ws-integrations-id-crm-fields-request
jsonld:
- class_count: 104
  name: Frontrunner Context
  property_count: 140
  slug: frontrunner-context
layout: provider
modified: '2026-12-16'
name: Frontrunner
nav: Providers
network: true
overview: 'Frontrunner is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Marketing Automation, Sales Enablement, and Data Enrichment.


  The Frontrunner catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Frontrunner''s developer surface includes CLI, documentation, and 11 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Frontrunner API Rules
  rule_count: 49
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 6
  slug: frontrunner-rules
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.19
      facet: regulatory
      mean: 15.1
      score: 13.8
      weight: 0.15
    base: 24.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.41
  coverage:
    artifact_dirs: 17
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 24.4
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
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Frontrunner Domain Security
  slug: frontrunner-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: frontrunner
tags:
- Company
- Artificial Intelligence
- Marketing Automation
- Sales Enablement
- Data Enrichment
website: https://usefr.com/
---
