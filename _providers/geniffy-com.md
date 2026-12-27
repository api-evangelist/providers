---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 59
  human_in_the_loop: 3
  name: Geniffy Agentic Access
  operation_count: 136
  slug: geniffy-com-agentic-access
  summary_line: 136 operations · 59 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.geniffy.com
  baseurl_source: declared
  description: The Account API from Geniffy — 2 operation(s) for account.
  name: Geniffy Account API
  slug: geniffy-com-account-api
- baseURL: https://api.geniffy.com
  baseurl_source: declared
  description: The Admin API from Geniffy — 15 operation(s) for admin.
  name: Geniffy Admin API
  slug: geniffy-com-admin-api
- baseURL: https://api.geniffy.com
  baseurl_source: declared
  description: The Developer API API from Geniffy — 35 operation(s) for developer api.
  name: Geniffy Developer API
  slug: geniffy-com-developer-api-api
- baseURL: https://api.geniffy.com
  baseurl_source: declared
  description: The docs API from Geniffy — 2 operation(s) for docs.
  name: Geniffy Docs API
  slug: geniffy-com-docs-api
- baseURL: https://api.geniffy.com
  baseurl_source: declared
  description: The Genify Backend API from Geniffy — 2 operation(s) for genify backend.
  name: Geniffy Genify Backend API
  slug: geniffy-com-genify-backend-api
- baseURL: https://api.geniffy.com
  baseurl_source: declared
  description: The Health API from Geniffy — 2 operation(s) for health.
  name: Geniffy Health API
  slug: geniffy-com-health-api
- baseURL: https://api.geniffy.com
  baseurl_source: declared
  description: The infrastructure API from Geniffy — 2 operation(s) for infrastructure.
  name: Geniffy Infrastructure API
  slug: geniffy-com-infrastructure-api
- baseURL: https://api.geniffy.com
  baseurl_source: declared
  description: The Memory app API from Geniffy — 35 operation(s) for memory app.
  name: Geniffy Memory app API
  slug: geniffy-com-memory-app-api
- baseURL: https://api.geniffy.com
  baseurl_source: declared
  description: The Payments API from Geniffy — 9 operation(s) for payments.
  name: Geniffy Payments API
  slug: geniffy-com-payments-api
- baseURL: https://api.geniffy.com
  baseurl_source: declared
  description: The Support API from Geniffy — 1 operation(s) for support.
  name: Geniffy Support API
  slug: geniffy-com-support-api
- baseURL: https://api.geniffy.com
  baseurl_source: declared
  description: The Users API from Geniffy — 1 operation(s) for users.
  name: Geniffy Users API
  slug: geniffy-com-users-api
- baseURL: https://api.geniffy.com
  baseurl_source: declared
  description: The Waitlist API from Geniffy — 8 operation(s) for waitlist.
  name: Geniffy Waitlist API
  slug: geniffy-com-waitlist-api
artifact_total: 51
common:
- group: other
  href: https://artifacts.apis.io/geniffy-com/capabilities/geniffy-com-capability-edges.yml
  title: Geniffy Business Capability Map
  type: CapabilityMap
  url: capabilities/geniffy-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/geniffy-com/agentic-access/geniffy-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/geniffy-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/geniffy-com/plans/geniffy-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/geniffy-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/geniffy-com/rules/geniffy-com-rules.yml
  title: ''
  type: Spectral
  url: rules/geniffy-com-rules.yml
- group: design
  href: https://artifacts.apis.io/geniffy-com/json-ld/geniffy-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/geniffy-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/geniffy-com/vocabulary/geniffy-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/geniffy-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/geniffy-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/geniffy-com/data-model/geniffy-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/geniffy-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/geniffy-com/changelog/geniffy-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/geniffy-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/geniffy-com/authentication/geniffy-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/geniffy-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/geniffy-com/errors/geniffy-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/geniffy-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/geniffy-com/conformance/geniffy-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/geniffy-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/geniffy-com/llms/geniffy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/geniffy-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/geniffy-com/well-known/geniffy-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/geniffy-com-security.txt
- group: agent
  href: https://artifacts.apis.io/geniffy-com/well-known/geniffy-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/geniffy-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/geniffy-com/hosts/geniffy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/geniffy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/geniffy-com/vendors/geniffy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/geniffy-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/geniffy-com/packages/geniffy-com-packages.yml
  title: ''
  type: SDKs
  url: packages/geniffy-com-packages.yml
- group: build
  href: https://artifacts.apis.io/geniffy-com/packages/geniffy-com-packages.yml
  title: ''
  type: Packages
  url: packages/geniffy-com-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://geniffy.com/solutions/support
- group: operate
  title: ''
  type: StatusPage
  url: https://geniffy.com/status
- group: auth
  title: ''
  type: Security
  url: https://geniffy.com/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Geniffy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://geniffy.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://geniffy.com/changelog
- group: auth
  href: https://artifacts.apis.io/geniffy-com/security/geniffy-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/geniffy-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/geniffy-com/security/geniffy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geniffy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://geniffy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.geniffy.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.geniffy.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.geniffy.com/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://geniffy.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://geniffy.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://geniffy.com/privacy
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/geniffy/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/geniffy/geniffy-claude-code
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/geniffy/geniffy-codex
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/geniffy/geniffy-cursor
created: '2026-11-09'
description: Geniffy provides memory infrastructure for AI applications and agents, turning every conversation, document and decision into lasting, verifiable knowledge served to any model in milliseconds. The platform enables persistent, searchable memory across interactions, supporting enterprise and developer use cases with scalable storage and fast retrieval.
image: https://geniffy.com/brand/og-card.png?v=20261018
json_schemas:
- name: AddIn
  property_count: 10
  slug: geniffy-com-add-in
- name: ContextIn
  property_count: 6
  slug: geniffy-com-app-memory-app-dev-api-context-in
- name: AskIn
  property_count: 2
  slug: geniffy-com-app-memory-app-router-ask-in
- name: ContextIn
  property_count: 4
  slug: geniffy-com-app-memory-app-router-context-in
- name: KeyIn
  property_count: 2
  slug: geniffy-com-app-memory-app-router-key-in
- name: NoteIn
  property_count: 5
  slug: geniffy-com-app-memory-app-router-note-in
- name: NoteIn
  property_count: 2
  slug: geniffy-com-app-memory-app-waitlist-note-in
- name: ApproveIn
  property_count: 1
  slug: geniffy-com-approve-in
- name: Body_add_file_api_memories_files_post
  property_count: 2
  slug: geniffy-com-body-add-file-api-memories-files-post
- name: BriefingOut
  property_count: 10
  slug: geniffy-com-briefing-out
- name: CheckoutIn
  property_count: 7
  slug: geniffy-com-checkout-in
- name: DeclineIn
  property_count: 1
  slug: geniffy-com-decline-in
- name: DocsQuestion
  property_count: 1
  slug: geniffy-com-docs-question
- name: ExportOut
  property_count: 9
  slug: geniffy-com-export-out
- name: ExtraIn
  property_count: 2
  slug: geniffy-com-extra-in
- name: FileIn
  property_count: 4
  slug: geniffy-com-file-in
- name: GateIn
  property_count: 1
  slug: geniffy-com-gate-in
- name: JoinIn
  property_count: 6
  slug: geniffy-com-join-in
- name: LinkIn
  property_count: 2
  slug: geniffy-com-link-in
- name: MeIn
  property_count: 3
  slug: geniffy-com-me-in
- name: PartnersResponse
  property_count: 3
  slug: geniffy-com-partners-response
- name: SegmentCounts
  property_count: 8
  slug: geniffy-com-segment-counts
- name: SupportIn
  property_count: 6
  slug: geniffy-com-support-in
- name: TodayResponse
  property_count: 4
  slug: geniffy-com-today-response
- name: UsageOut
  property_count: 13
  slug: geniffy-com-usage-out
- name: UserListResponse
  property_count: 5
  slug: geniffy-com-user-list-response
- name: UserNote
  property_count: 5
  slug: geniffy-com-user-note
- name: UserRecentActionsResponse
  property_count: 4
  slug: geniffy-com-user-recent-actions-response
- name: VerifyIn
  property_count: 3
  slug: geniffy-com-verify-in
jsonld:
- class_count: 120
  name: Geniffy Com Context
  property_count: 246
  slug: geniffy-com-context
layout: provider
modified: '2026-11-09'
name: Geniffy
nav: Providers
network: true
overview: 'Geniffy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Account API, Admin API, Developer API, and 9 more. Tagged areas include Artificial Intelligence, Memory, Infrastructure, Platform, and Enterprise.


  The Geniffy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Geniffy''s developer surface includes changelog, authentication, support, documentation, API reference, getting-started guide, pricing, and 31 more developer resources.'
plans:
- name: Geniffy Plans Pricing
  plan_count: 4
  slug: geniffy-com-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Geniffy API Rules
  rule_count: 44
  severity_counts:
    error: 33
    hint: 0
    info: 3
    warn: 8
  slug: geniffy-com-rules
score:
  band: strong
  composite: 59.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 53.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.99
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 61.6
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.0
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
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/geniffy-com/geniffy-com-2026-12-08T211651.png
security:
- kind: authentication
  name: Geniffy Authentication
  slug: geniffy-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Geniffy Domain Security
  slug: geniffy-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Geniffy Vulnerability Disclosure
  slug: geniffy-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: geniffy-com-account-sign-out
  slug: geniffy-com-account-sign-out
  url: https://artifacts.apis.io/geniffy-com/skills/geniffy-com-account-sign-out.md
- name: geniffy-com-add-and-search-memory
  slug: geniffy-com-add-and-search-memory
  url: https://artifacts.apis.io/geniffy-com/skills/geniffy-com-add-and-search-memory.md
- name: geniffy-com-admin-create-user-note
  slug: geniffy-com-admin-create-user-note
  url: https://artifacts.apis.io/geniffy-com/skills/geniffy-com-admin-create-user-note.md
slug: geniffy-com
tags:
- Artificial Intelligence
- Memory
- Infrastructure
- Platform
- Enterprise
website: https://geniffy.com/
---
