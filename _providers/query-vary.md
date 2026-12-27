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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Query Vary Agentic Access
  operation_count: 1
  slug: query-vary-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://api.queryvary.com
  baseurl_source: declared
  description: The Qv1 API from Query Vary, for qv1.
  name: Query Vary Qv1 API
  slug: query-vary-qv1-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/query-vary/agentic-access/query-vary-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/query-vary-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/query-vary/rules/query-vary-rules.yml
  title: ''
  type: Spectral
  url: rules/query-vary-rules.yml
- group: design
  href: https://artifacts.apis.io/query-vary/conventions/query-vary-conventions.yml
  title: ''
  type: Conventions
  url: conventions/query-vary-conventions.yml
- group: design
  href: https://artifacts.apis.io/query-vary/errors/query-vary-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/query-vary-problem-types.yml
- group: design
  href: https://artifacts.apis.io/query-vary/conformance/query-vary-conformance.yml
  title: ''
  type: Conformance
  url: conformance/query-vary-conformance.yml
- group: agent
  href: https://artifacts.apis.io/query-vary/llms/query-vary-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/query-vary-llms.txt
- group: agent
  href: https://artifacts.apis.io/query-vary/well-known/query-vary-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/query-vary-well-known.yml
- group: other
  href: https://artifacts.apis.io/query-vary/hosts/query-vary-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/query-vary-hosts.yml
- group: build
  href: https://artifacts.apis.io/query-vary/integrations/query-vary-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/query-vary-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/query-vary/vendors/query-vary-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/query-vary-vendors.yml
- group: auth
  href: https://artifacts.apis.io/query-vary/authentication/query-vary-authentication.yml
  title: ''
  type: Authentication
  url: authentication/query-vary-authentication.yml
- group: auth
  href: https://artifacts.apis.io/query-vary/security/query-vary-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/query-vary-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://queryvary.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.queryvary.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.queryvary.com/reference/getting-started-with-your-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.queryvary.com/docs/getting-started-with-query
coverage:
  checked: '2026-12-23'
  detail: Query Vary's marketing site, Standard API host (api.queryvary.com, 522 origin unreachable) and web app no longer answer; only its ReadMe documentation at docs.queryvary.com, which describes a single POST /qv1/chat template endpoint, is still served.
  evidence:
  - status: 522
    url: https://api.queryvary.com/
  - status: 403
    url: https://www.queryvary.com/
  - status: 400
    url: https://app.queryvary.com/
  - status: 200
    url: https://docs.queryvary.com/reference/python-integration
  reason: defunct
  state: none
created: '2026-12-23'
description: Query Vary is a Y Combinator-backed prompt engineering and LLM evaluation platform that lets developers design prompt templates, generate and grade test prompts across OpenAI, Anthropic Claude and Google models, compare templates side by side, and connect a finished template to an application through its Standard API, Slack or WhatsApp (via Twilio). Its ReadMe documentation remains online, but as of 2026-12-23 the marketing site and the API host no longer answer.
layout: provider
modified: '2026-12-23'
name: Query Vary
nav: Providers
network: true
overview: 'Query Vary publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Qv1 API. Tagged areas include Company, Artificial Intelligence, LLM, Prompt Engineering, and LLM Evaluation.


  The Query Vary catalog on APIs.io includes 1 Spectral governance ruleset.


  Query Vary''s developer surface includes authentication, documentation, API reference, getting-started guide, and 12 more developer resources.'
plans:
- name: Query Vary Plans Pricing
  plan_count: 0
  slug: query-vary-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Query Vary Rate Limits
  slug: query-vary-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Query Vary API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: query-vary-rules
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.15
  coverage:
    artifact_dirs: 18
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 61.5
    developer_ergonomics: 39.5
    discoverability: 80.4
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Query Vary Authentication
  slug: query-vary-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Query Vary Domain Security
  slug: query-vary-domain-security
  summary_line: DMARC
slug: query-vary
tags:
- Company
- Artificial Intelligence
- LLM
- Prompt Engineering
- LLM Evaluation
- Developer Tools
website: https://queryvary.com
---
