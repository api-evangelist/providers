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
    agent_skills: documented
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
    event_surface_described: verified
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
  score: 27.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for starting security assessments, retrieving findings and reports.
  name: CodeWall API
  slug: codewall-api
- baseURL: https://api.codewall.ai
  baseurl_source: declared
  description: CodeWall API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-22); not the provider's own document.
  name: CodeWall API
  slug: codewall-ai-api
artifact_total: 15
asyncapis:
- description: ''
  name: Codewall Ai Webhooks
  slug: codewall-ai-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/codewall-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/codewall-ai/rate-limits/codewall-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/codewall-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/codewall-ai/rules/codewall-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/codewall-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/codewall-ai/json-ld/codewall-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/codewall-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/codewall-ai/vocabulary/codewall-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/codewall-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/codewall-ai/asyncapi/codewall-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/codewall-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/codewall-ai/data-model/codewall-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/codewall-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/codewall-ai/security/codewall-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/codewall-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/codewall-ai/authentication/codewall-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/codewall-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/codewall-ai/conformance/codewall-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/codewall-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/codewall-ai/llms/codewall-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codewall-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/codewall-ai/well-known/codewall-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/codewall-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/codewall-ai/well-known/codewall-ai-platform-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/codewall-ai-platform-security.txt
- group: agent
  href: https://artifacts.apis.io/codewall-ai/well-known/codewall-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/codewall-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/codewall-ai/hosts/codewall-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/codewall-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/codewall-ai/vendors/codewall-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/codewall-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://codewall.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://codewall.ai/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://codewall.ai/news
- group: other
  title: ''
  type: Leadership
  url: https://codewall.ai/team
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.codewall.ai/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.codewall.ai/getting-started
- group: auth
  href: https://artifacts.apis.io/codewall-ai/security/codewall-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/codewall-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/codewall-ai/security/codewall-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codewall-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://codewall.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.codewall.ai/api-reference
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 401
    url: https://api.codewall.ai/mcp/v1
  - status: 200
    url: https://codewall.ai
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: CodeWall provides continuous AI‑powered penetration testing, running black‑box security assessments against approved targets without requiring source code. It helps teams detect vulnerabilities early, verify fixes, and integrate security testing into CI pipelines, offering detailed findings and reports.
image: https://cdn.sanity.io/images/ngxy8esl/production/25f5911e0f644dbf83d59d3121dadd497d69d12c-1200x675.jpg?rect=0,25,1200,627&w=1200&h=627&fit=crop
json_schemas:
- name: GetV1RunsRunidResponse
  property_count: 10
  slug: codewall-ai-get-v1-runs-runid-response
- name: PatchV1WebhookEndpointsIdRequest
  property_count: 5
  slug: codewall-ai-patch-v1-webhook-endpoints-id-request
- name: PostMcpRequest
  property_count: 4
  slug: codewall-ai-post-mcp-request
- name: PostMcpRequest2
  property_count: 6
  slug: codewall-ai-post-mcp-request2
- name: PostMcpResponse
  property_count: 4
  slug: codewall-ai-post-mcp-response
- name: PostV1RunsRequest
  property_count: 3
  slug: codewall-ai-post-v1-runs-request
jsonld:
- class_count: 19
  name: Codewall Ai Context
  property_count: 46
  slug: codewall-ai-context
layout: provider
modified: '2026-12-22'
name: CodeWall
nav: Providers
network: true
overview: 'CodeWall is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Penetration Testing, Artificial Intelligence, and Continuous Integration.


  The CodeWall catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  CodeWall''s developer surface includes authentication, changelog, getting-started guide, documentation, and 22 more developer resources.'
random_paper: 10
rate_limits:
- limit_count: 1
  name: CodeWall Rate Limits
  slug: codewall-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: CodeWall API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 3
  slug: codewall-ai-rules
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 38.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.4
  coverage:
    artifact_dirs: 20
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 33.6
    developer_ergonomics: 38.8
    discoverability: 78.6
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CodeWall Authentication
  slug: codewall-ai-authentication
  summary_line: 7 schemes
- kind: domain-security
  name: CodeWall Domain Security
  slug: codewall-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CodeWall Vulnerability Disclosure
  slug: codewall-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: codewall-ai
tags:
- Company
- Security
- Penetration Testing
- Artificial Intelligence
- Continuous Integration
website: https://codewall.ai
---
