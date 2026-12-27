---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://mcp.mmwhub.tech
  baseurl_source: declared
  description: 'MMW API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: MMW API
  slug: mmwhub-tech-api
artifact_total: 7
common:
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mmwhub.tech/reference/mcp-tools/
- group: commercial
  href: https://artifacts.apis.io/mmwhub-tech/plans/mmwhub-tech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mmwhub-tech-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mmwhub-tech/rules/mmwhub-tech-rules.yml
  title: ''
  type: Spectral
  url: rules/mmwhub-tech-rules.yml
- group: design
  href: https://artifacts.apis.io/mmwhub-tech/json-ld/mmwhub-tech-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mmwhub-tech-context.jsonld
- group: design
  href: https://artifacts.apis.io/mmwhub-tech/vocabulary/mmwhub-tech-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mmwhub-tech-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mmwhub-tech/data-model/mmwhub-tech-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mmwhub-tech-data-model.yml
- group: operate
  href: https://artifacts.apis.io/mmwhub-tech/changelog/mmwhub-tech-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mmwhub-tech-changelog.yml
- group: auth
  href: https://artifacts.apis.io/mmwhub-tech/authentication/mmwhub-tech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mmwhub-tech-authentication.yml
- group: design
  href: https://artifacts.apis.io/mmwhub-tech/conformance/mmwhub-tech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mmwhub-tech-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mmwhub-tech/llms/mmwhub-tech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mmwhub-tech-llms.txt
- group: agent
  href: https://artifacts.apis.io/mmwhub-tech/well-known/mmwhub-tech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mmwhub-tech-well-known.yml
- group: other
  href: https://artifacts.apis.io/mmwhub-tech/hosts/mmwhub-tech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mmwhub-tech-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/modelcontextprotocol
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.mmwhub.ru/reference/mcp-tools/
- group: auth
  href: https://artifacts.apis.io/mmwhub-tech/security/mmwhub-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mmwhub-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mmwhub.tech/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mmwhub.tech/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mmwhub.tech/start/quickstart/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mmwhub.tech/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mmwhub.tech/privacy.html
coverage:
  checked: '2026-11-18'
  detail: Documentation is markdown but provides no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://docs.mmwhub.tech/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: MMW provides shared memory for AI assistants, enabling teams to save and retrieve important decisions, notes, and context across ChatGPT, Claude, Codex, and Telegram clients. It offers role‑based access, organization structures, and secure storage with granular permissions, supporting free trials and paid plans for teams and enterprises.
image: https://mmwhub.tech/icon.png
json_schemas:
- name: PostMcpRequest
  property_count: 4
  slug: mmwhub-tech-post-mcp-request
jsonld:
- class_count: 1
  name: Mmwhub Tech Context
  property_count: 4
  slug: mmwhub-tech-context
layout: provider
modified: '2026-11-18'
name: MMW
nav: Providers
network: true
overview: 'MMW is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Memory, Collaboration, and Software-as-a-Service.


  The MMW catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MMW''s developer surface includes API reference, changelog, authentication, documentation, getting-started guide, and 15 more developer resources.'
plans:
- name: MMW Plans Pricing
  plan_count: 7
  slug: mmwhub-tech-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: MMW API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: mmwhub-tech-rules
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 36.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.36
  coverage:
    artifact_dirs: 19
    catalog_earned: 65.2
    catalog_earned_first_party: 12.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.4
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
  name: MMW Authentication
  slug: mmwhub-tech-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: MMW Domain Security
  slug: mmwhub-tech-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: mmwhub-tech
tags:
- Company
- Artificial Intelligence
- Memory
- Collaboration
- Software-as-a-Service
website: https://mmwhub.tech/
---
