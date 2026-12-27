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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 20.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Cloud Chat API lets you read and manage your Cloud Chat data.
  name: Cloud Chat API
  slug: cloud-chat-api
- baseURL: https://api.cloudhumans.com/cloudchat
  baseurl_source: declared
  description: Cloud Humans API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-14); not the provider's own document.
  name: Cloud Humans API
  slug: cloud-humans-api
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/cloud-humans/rules/cloud-humans-rules.yml
  title: ''
  type: Spectral
  url: rules/cloud-humans-rules.yml
- group: design
  href: https://artifacts.apis.io/cloud-humans/json-ld/cloud-humans-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloud-humans-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloud-humans/vocabulary/cloud-humans-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cloud-humans-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cloud-humans/data-model/cloud-humans-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cloud-humans-data-model.yml
- group: auth
  href: https://artifacts.apis.io/cloud-humans/authentication/cloud-humans-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloud-humans-authentication.yml
- group: design
  href: https://artifacts.apis.io/cloud-humans/conformance/cloud-humans-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloud-humans-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cloud-humans/llms/cloud-humans-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloud-humans-llms.txt
- group: other
  href: https://artifacts.apis.io/cloud-humans/a2a/cloud-humans-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/cloud-humans-a2a.yml
- group: agent
  href: https://artifacts.apis.io/cloud-humans/well-known/cloud-humans-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cloud-humans-well-known.yml
- group: other
  href: https://artifacts.apis.io/cloud-humans/hosts/cloud-humans-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloud-humans-hosts.yml
- group: other
  href: https://artifacts.apis.io/cloud-humans/vendors/cloud-humans-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cloud-humans-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloudhumans.com/terms
- group: auth
  title: ''
  type: Security
  url: https://cloudhumans.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cloudhumans.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://cloudchat.cloudhumans.com/app/login
- group: company
  title: ''
  type: Blog
  url: https://cloudhumans.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cloudhumans.com/api-reference/cloudchat/overview
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cloudhumans.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cloudhumans
- group: auth
  href: https://artifacts.apis.io/cloud-humans/security/cloud-humans-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloud-humans-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cloudhumans.com
coverage:
  checked: '2026-12-14'
  detail: Documentation provides a Base URL but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec is publicly available.
  evidence:
  - status: 200
    url: https://docs.cloudhumans.com/api-reference/cloudchat/overview
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Cloud Humans provides AI‑powered customer service automation, enabling businesses to scale support with intelligent chatbots, reduce costs, improve CSAT, and centralize communication channels across voice, chat, and messaging platforms. The platform leverages advanced natural language processing to understand and resolve customer inquiries, offering integrations with existing CRM and help‑desk tools.
image: https://framerusercontent.com/images/rHE0ZEVWBdYhM0cQ93m8EvWhxxI.png
json_schemas:
- name: GetV1AccountsAccountidLabelsLabelidResponse
  property_count: 7
  slug: cloud-humans-get-v1-accounts-accountid-labels-labelid-response
- name: GetV1AccountsAccountidTeamsTeamidResponse
  property_count: 7
  slug: cloud-humans-get-v1-accounts-accountid-teams-teamid-response
- name: GetV1TenantsTenantAssistantsIdResponse
  property_count: 7
  slug: cloud-humans-get-v1-tenants-tenant-assistants-id-response
jsonld:
- class_count: 3
  name: Cloud Humans Context
  property_count: 0
  slug: cloud-humans-context
layout: provider
modified: '2026-12-14'
name: Cloud Humans
nav: Providers
network: true
overview: 'Cloud Humans is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The Cloud Humans catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cloud Humans'' developer surface includes authentication, engineering blog, API reference, documentation, and 17 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Cloud Humans API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: cloud-humans-rules
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 15.1
      score: 25.9
      weight: 0.15
    base: 28.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.1
  coverage:
    artifact_dirs: 19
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
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 30.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Cloud Humans Authentication
  slug: cloud-humans-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Cloud Humans Domain Security
  slug: cloud-humans-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cloud-humans
tags:
- Company
website: https://www.cloudhumans.com
---
