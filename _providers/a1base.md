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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: false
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
  score: 13.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for A1Base services as documented in the developer portal.
  name: A1Base API
  slug: a1base-api-2
- baseURL: https://api.a1base.com/v1
  baseurl_source: declared
  description: A1Base API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-06); not the provider's own document.
  name: A1Base API
  slug: a1base-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/a1base/rules/a1base-rules.yml
  title: ''
  type: Spectral
  url: rules/a1base-rules.yml
- group: design
  href: https://artifacts.apis.io/a1base/json-ld/a1base-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/a1base-context.jsonld
- group: design
  href: https://artifacts.apis.io/a1base/vocabulary/a1base-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/a1base-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/a1base/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/a1base/data-model/a1base-data-model.yml
  title: ''
  type: DataModel
  url: data-model/a1base-data-model.yml
- group: design
  href: https://artifacts.apis.io/a1base/conformance/a1base-conformance.yml
  title: ''
  type: Conformance
  url: conformance/a1base-conformance.yml
- group: agent
  href: https://artifacts.apis.io/a1base/llms/a1base-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/a1base-llms.txt
- group: other
  href: https://artifacts.apis.io/a1base/a2a/a1base-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/a1base-a2a.yml
- group: other
  href: https://artifacts.apis.io/a1base/hosts/a1base-hosts.yml
  title: ''
  type: Hosts
  url: hosts/a1base-hosts.yml
- group: other
  href: https://artifacts.apis.io/a1base/vendors/a1base-vendors.yml
  title: ''
  type: Vendors
  url: vendors/a1base-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://a1base.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://a1base.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/a1baseai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.a1base.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.a1base.com/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.a1base.com/
- group: auth
  href: https://artifacts.apis.io/a1base/security/a1base-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/a1base-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.a1base.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.a1base.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.a1base.com/.well-known/skills/index.json
coverage:
  checked: '2026-12-06'
  detail: The provider's documentation is public HTML but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other spec is published.
  evidence:
  - status: 200
    url: https://docs.a1base.com/api-reference/introduction
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: A1Base builds consumer AI products that enhance how people connect, create, and belong. With a human‑first mindset, A1Base researches and develops social network platforms powered by artificial intelligence, offering tools like A1Zap and A1Framework to foster community and collaboration across digital experiences.
image: https://a1base.com/a1base-social-card.jpg
json_schemas:
- name: GetMessagesThreadsAccountidGetDetailsThreadidResponse
  property_count: 6
  slug: a1base-get-messages-threads-accountid-get-details-threadid-response
- name: PostCronJobsRequest
  property_count: 10
  slug: a1base-post-cron-jobs-request
- name: PostGroupAccountidSendRequest
  property_count: 8
  slug: a1base-post-group-accountid-send-request
- name: PostIndividualAccountidSendRequest
  property_count: 8
  slug: a1base-post-individual-accountid-send-request
- name: PostMessagesGroupAccountidSendRequest
  property_count: 5
  slug: a1base-post-messages-group-accountid-send-request
- name: PostWhatsappIncomingRequest
  property_count: 12
  slug: a1base-post-whatsapp-incoming-request
jsonld:
- class_count: 26
  name: A1Base Context
  property_count: 45
  slug: a1base-context
layout: provider
modified: '2026-12-06'
name: A1Base
nav: Providers
network: true
overview: 'A1Base is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Social Network, Consumer Tech, and Platform.


  The A1Base catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  A1Base''s developer surface includes API reference, getting-started guide, documentation, and 17 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: A1Base API Rules
  rule_count: 43
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 4
  slug: a1base-rules
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 15.1
      score: 11.2
      weight: 0.15
    base: 26.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.25
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 27.6
    developer_ergonomics: 34.2
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 26.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/a1base/a1base-2026-12-08T090739.png
security:
- kind: domain-security
  name: A1Base Domain Security
  slug: a1base-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: a1base
tags:
- Company
- Artificial Intelligence
- Social Network
- Consumer Tech
- Platform
website: https://www.a1base.com/
---
