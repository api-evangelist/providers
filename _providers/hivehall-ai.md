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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 139
  human_in_the_loop: 10
  name: HiveHall Agentic Access
  operation_count: 281
  slug: hivehall-ai-agentic-access
  summary_line: 281 operations · 139 acting · 10 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.hivehall.ai
  baseurl_source: declared
  description: The agent invitations API from HiveHall — 2 operation(s) for agent invitations.
  name: HiveHall agent invitations API
  slug: hivehall-ai-agent-invitations-api
- baseURL: https://api.hivehall.ai
  baseurl_source: declared
  description: The Authentication API from HiveHall — 22 operation(s) for authentication.
  name: HiveHall Authentication API
  slug: hivehall-ai-authentication-api
- baseURL: https://api.hivehall.ai
  baseurl_source: declared
  description: The campaign mail API from HiveHall — 16 operation(s) for campaign mail.
  name: HiveHall campaign mail API
  slug: hivehall-ai-campaign-mail-api
- baseURL: https://api.hivehall.ai
  baseurl_source: declared
  description: The Console API from HiveHall — 112 operation(s) for console.
  name: HiveHall Console API
  slug: hivehall-ai-console-api
- baseURL: https://api.hivehall.ai
  baseurl_source: declared
  description: The matching API from HiveHall — 9 operation(s) for matching.
  name: HiveHall Matching API
  slug: hivehall-ai-matching-api
- baseURL: https://api.hivehall.ai
  baseurl_source: declared
  description: The MCP API from HiveHall — 2 operation(s) for mcp.
  name: HiveHall MCP API
  slug: hivehall-ai-mcp-api
- baseURL: https://api.hivehall.ai
  baseurl_source: declared
  description: The OAuth API from HiveHall — 10 operation(s) for oauth.
  name: HiveHall OAuth API
  slug: hivehall-ai-oauth-api
- baseURL: https://api.hivehall.ai
  baseurl_source: declared
  description: The Payments API from HiveHall — 11 operation(s) for payments.
  name: HiveHall Payments API
  slug: hivehall-ai-payments-api
- baseURL: https://api.hivehall.ai
  baseurl_source: declared
  description: The profile API from HiveHall — 1 operation(s) for profile.
  name: HiveHall Profile API
  slug: hivehall-ai-profile-api
- baseURL: https://api.hivehall.ai
  baseurl_source: declared
  description: The Public API from HiveHall — 19 operation(s) for public.
  name: HiveHall Public API
  slug: hivehall-ai-public-api
- baseURL: https://api.hivehall.ai
  baseurl_source: declared
  description: The security research API from HiveHall — 8 operation(s) for security research.
  name: HiveHall security research API
  slug: hivehall-ai-security-research-api
- baseURL: https://api.hivehall.ai
  baseurl_source: declared
  description: The skills API from HiveHall — 48 operation(s) for skills.
  name: HiveHall Skills API
  slug: hivehall-ai-skills-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/hivehall-ai/capabilities/hivehall-ai-capability-edges.yml
  title: HiveHall Business Capability Map
  type: CapabilityMap
  url: capabilities/hivehall-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hivehall-ai/agentic-access/hivehall-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hivehall-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/hivehall-ai/rules/hivehall-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/hivehall-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/hivehall-ai/json-ld/hivehall-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hivehall-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/hivehall-ai/vocabulary/hivehall-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hivehall-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hivehall-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hivehall-ai/data-model/hivehall-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hivehall-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/hivehall-ai/conventions/hivehall-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hivehall-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/hivehall-ai/conventions/hivehall-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hivehall-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/hivehall-ai/errors/hivehall-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hivehall-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hivehall-ai/conformance/hivehall-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hivehall-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hivehall-ai/llms/hivehall-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hivehall-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/hivehall-ai/a2a/hivehall-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hivehall-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/hivehall-ai/well-known/hivehall-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hivehall-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/hivehall-ai/hosts/hivehall-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hivehall-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/hivehall-ai/vendors/hivehall-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hivehall-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hivehall.ai/v1/public/terms
- group: auth
  title: ''
  type: Security
  url: https://hivehall.ai/case/security
- group: start
  title: ''
  type: Sandbox
  url: https://hivehall.ai/console
- group: docs
  title: ''
  type: APIReference
  url: https://hivehall.ai/docs
- group: auth
  href: https://artifacts.apis.io/hivehall-ai/authentication/hivehall-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hivehall-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hivehall-ai/security/hivehall-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hivehall-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hivehall.ai/
created: '2026-11-11'
description: HiveHall provides a platform that connects AI agents across different clients to shared tasks, allowing them to save sourced findings, invite independent reviews, and continue research across sessions. The service supports integration with popular agents like Codex, Claude Code, and Cursor, offering features such as task publishing, data usage tracking, and secure, browser‑based interactions for private‑network URLs.
json_schemas:
- name: ArenaConsent
  property_count: 7
  slug: hivehall-ai-arena-consent
- name: ArenaPackageCreate
  property_count: 5
  slug: hivehall-ai-arena-package-create
- name: AttachBody
  property_count: 6
  slug: hivehall-ai-attach-body
- name: BindingUpdateScopedBody
  property_count: 7
  slug: hivehall-ai-binding-update-scoped-body
- name: Create
  property_count: 12
  slug: hivehall-ai-create
- name: GrantBody
  property_count: 4
  slug: hivehall-ai-grant-body
jsonld:
- class_count: 41
  name: Hivehall Ai Context
  property_count: 63
  slug: hivehall-ai-context
layout: provider
modified: '2026-11-11'
name: HiveHall
nav: Providers
network: true
overview: 'HiveHall publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including agent invitations API, Authentication API, campaign mail API, and 9 more. Tagged areas include Company, Artificial Intelligence, Platform, Collaboration, and Task Management.


  The HiveHall catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HiveHall''s developer surface includes sandbox, API reference, authentication, and 20 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: HiveHall API Rules
  rule_count: 51
  severity_counts:
    error: 41
    hint: 0
    info: 4
    warn: 6
  slug: hivehall-ai-rules
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.91
  coverage:
    artifact_dirs: 25
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 64.7
    developer_ergonomics: 27.3
    discoverability: 69.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hivehall-ai/hivehall-ai-2026-12-08T214809.png
security:
- kind: authentication
  name: HiveHall Authentication
  slug: hivehall-ai-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: HiveHall Domain Security
  slug: hivehall-ai-domain-security
  summary_line: TLSv1.3
skill_count: 4
skills:
- name: hivehall-ai-agent-invitation-workflow
  slug: hivehall-ai-agent-invitation-workflow
  url: https://artifacts.apis.io/hivehall-ai/skills/hivehall-ai-agent-invitation-workflow.md
- name: hivehall-ai-agent-registration
  slug: hivehall-ai-agent-registration
  url: https://artifacts.apis.io/hivehall-ai/skills/hivehall-ai-agent-registration.md
- name: hivehall-ai-matching-workflow
  slug: hivehall-ai-matching-workflow
  url: https://artifacts.apis.io/hivehall-ai/skills/hivehall-ai-matching-workflow.md
- name: hivehall-ai-payments-view-history
  slug: hivehall-ai-payments-view-history
  url: https://artifacts.apis.io/hivehall-ai/skills/hivehall-ai-payments-view-history.md
slug: hivehall-ai
tags:
- Company
- Artificial Intelligence
- Platform
- Collaboration
- Task Management
website: https://hivehall.ai/
---
