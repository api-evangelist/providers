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
  score: 24.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Callbook AI Agentic Access
  operation_count: 5
  slug: callbook-ai-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.callbook.ai
  baseurl_source: declared
  description: Endpoints for triggering and managing AI-driven calls.
  name: Callbook AI Calls API
  slug: callbook-ai-calls-api
- baseURL: https://api.callbook.ai
  baseurl_source: declared
  description: The Voice Notes API from Callbook AI, for voice notes.
  name: Callbook AI Voice Notes API
  slug: callbook-ai-voice-notes-api
- baseURL: https://api.callbook.ai
  baseurl_source: declared
  description: Endpoints for receiving call results or other notifications.
  name: Callbook AI Webhooks API
  slug: callbook-ai-webhooks-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/callbook-ai/agentic-access/callbook-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/callbook-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/callbook-ai/rules/callbook-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/callbook-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/callbook-ai/vocabulary/callbook-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/callbook-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/callbook-ai/errors/callbook-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/callbook-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/callbook-ai/conformance/callbook-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/callbook-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/callbook-ai/llms/callbook-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/callbook-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/callbook-ai/hosts/callbook-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/callbook-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/callbook-ai/vendors/callbook-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/callbook-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.callbook.ai/terms-of-use/
- group: auth
  title: ''
  type: Security
  url: https://www.callbook.ai/security/
- group: start
  title: ''
  type: Login
  url: https://app.callbook.ai/login
- group: auth
  href: https://artifacts.apis.io/callbook-ai/authentication/callbook-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/callbook-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/callbook-ai/security/callbook-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/callbook-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://callbook.ai
- group: docs
  title: ''
  type: Documentation
  url: https://www.callbook.ai/developers.html
- group: company
  title: ''
  type: Blog
  url: https://www.callbook.ai/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.callbook.ai/privacy-policy/
created: '2026-12-13'
description: Callbook AI is an AI‑powered collections agency that locates, contacts, and negotiates with borrowers via calls, SMS, and email. Backed by Y Combinator, it offers a REST API for triggering calls, receiving webhooks, generating voice notes, and retrieving analytics, helping lenders automate and optimize debt‑recovery workflows.
layout: provider
modified: '2026-12-13'
name: Callbook AI
nav: Providers
network: true
overview: 'Callbook AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Calls API, Voice Notes API, and Webhooks API. Tagged areas include Company, Artificial Intelligence, Collection, and Fintech.


  The Callbook AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Callbook AI''s developer surface includes authentication, documentation, engineering blog, and 14 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Callbook AI API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: callbook-ai-rules
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 15.1
      score: 24.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.96
  coverage:
    artifact_dirs: 17
    catalog_earned: 35.8
    catalog_earned_first_party: 0.0
    catalog_gap: 79.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 56.7
    developer_ergonomics: 23.3
    discoverability: 60.7
    operational_transparency: 9.5
  previous_composite: 35.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Callbook AI Authentication
  slug: callbook-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Callbook AI Domain Security
  slug: callbook-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: callbook-ai
tags:
- Company
- Artificial Intelligence
- Collection
- Fintech
website: https://callbook.ai
---
