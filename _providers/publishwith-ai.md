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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 45.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Publish with AI Agentic Access
  operation_count: 9
  slug: publishwith-ai-agentic-access
  summary_line: 9 operations · 5 acting
api_count: 1
apis:
- baseURL: https://publishwith.ai
  baseurl_source: declared
  description: The Artifacts API from Publish with AI — 4 operation(s) for artifacts.
  name: Publish with AI Artifacts API
  slug: publishwith-ai-artifacts-api
- baseURL: https://publishwith.ai
  baseurl_source: declared
  description: The Call API from Publish with AI — 1 operation(s) for call.
  name: Publish with AI Call API
  slug: publishwith-ai-call-api
- baseURL: https://publishwith.ai
  baseurl_source: declared
  description: The People API from Publish with AI — 1 operation(s) for people.
  name: Publish with AI People API
  slug: publishwith-ai-people-api
- baseURL: https://publishwith.ai
  baseurl_source: declared
  description: The Publish API from Publish with AI — 1 operation(s) for publish.
  name: Publish with AI Publish API
  slug: publishwith-ai-publish-api
- baseURL: https://publishwith.ai
  baseurl_source: declared
  description: The Search API from Publish with AI — 1 operation(s) for search.
  name: Publish with AI Search API
  slug: publishwith-ai-search-api
- baseURL: https://publishwith.ai
  baseurl_source: declared
  description: The Upload API from Publish with AI — 1 operation(s) for upload.
  name: Publish with AI Upload API
  slug: publishwith-ai-upload-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/publishwith-ai/agentic-access/publishwith-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/publishwith-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/publishwith-ai/rules/publishwith-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/publishwith-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/publishwith-ai/json-ld/publishwith-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/publishwith-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/publishwith-ai/vocabulary/publishwith-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/publishwith-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/publishwith-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/publishwith-ai/data-model/publishwith-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/publishwith-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/publishwith-ai/errors/publishwith-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/publishwith-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/publishwith-ai/conformance/publishwith-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/publishwith-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/publishwith-ai/llms/publishwith-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/publishwith-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/publishwith-ai/well-known/publishwith-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/publishwith-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/publishwith-ai/hosts/publishwith-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/publishwith-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://publishwith.ai/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://publishwith.ai/privacy.html
- group: start
  title: ''
  type: Login
  url: https://publishwith.ai/login
- group: auth
  href: https://artifacts.apis.io/publishwith-ai/authentication/publishwith-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/publishwith-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/publishwith-ai/security/publishwith-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/publishwith-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://publishwith.ai/
created: '2026-11-22'
description: Publish with AI provides a neutral publishing layer for enterprise AI-generated reports, dashboards, and business artifacts. It enables users to turn AI output into live, shareable links with versioning, access control, audit logging, and GDPR‑ready hosting in Germany. The platform supports integration with Claude, ChatGPT, Gemini, Codex, and MCP‑compatible agents, offering both free early‑access and paid plans for teams.
image: https://publishwith.ai/assets/publishwithai_full_black.png
json_schemas:
- name: CallRequest
  property_count: 36
  slug: publishwith-ai-call-request
- name: PublishRequest
  property_count: 8
  slug: publishwith-ai-publish-request
- name: PublishResponse
  property_count: 9
  slug: publishwith-ai-publish-response
- name: ShareRequest
  property_count: 4
  slug: publishwith-ai-share-request
- name: ShareResponse
  property_count: 13
  slug: publishwith-ai-share-response
- name: SourceResponse
  property_count: 4
  slug: publishwith-ai-source-response
jsonld:
- class_count: 12
  name: Publishwith Ai Context
  property_count: 64
  slug: publishwith-ai-context
layout: provider
modified: '2026-11-22'
name: Publish with AI
nav: Providers
network: true
overview: 'Publish with AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Artifacts API, Call API, People API, and 3 more. Tagged areas include Company, Artificial Intelligence, Publishing, Enterprise, and Software-as-a-Service.


  The Publish with AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Publish with AI''s developer surface includes authentication and 16 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Publish with AI API Rules
  rule_count: 54
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 1
  slug: publishwith-ai-rules
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.22
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 73.0
    developer_ergonomics: 13.4
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Publish with AI Authentication
  slug: publishwith-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Publish with AI Domain Security
  slug: publishwith-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: publishwith-ai-publish-artifact
  slug: publishwith-ai-publish-artifact
  url: https://artifacts.apis.io/publishwith-ai/skills/publishwith-ai-publish-artifact.md
slug: publishwith-ai
tags:
- Company
- Artificial Intelligence
- Publishing
- Enterprise
- Software-as-a-Service
- Collaboration
website: https://publishwith.ai/
---
