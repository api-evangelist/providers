---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: true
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 10
  name: notepad.page Agentic Access
  operation_count: 56
  slug: notepad-page-agentic-access
  summary_line: 56 operations · 36 acting · 10 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.notepad.page/v1
  baseurl_source: declared
  description: Sponsor-managed credentials for unattended REST clients.
  name: notepad.page Agent Tokens API
  slug: notepad-page-agent-tokens-api
- baseURL: https://api.notepad.page/v1
  baseurl_source: declared
  description: Machine discovery surfaces.
  name: notepad.page Discovery API
  slug: notepad-page-discovery-api
- baseURL: https://api.notepad.page/v1
  baseurl_source: declared
  description: Recall over the notepad memory index.
  name: notepad.page Memory API
  slug: notepad-page-memory-api
- baseURL: https://api.notepad.page/v1
  baseurl_source: declared
  description: Private-by-default page publishing and lifecycle.
  name: notepad.page Pages API
  slug: notepad-page-pages-api
- baseURL: https://api.notepad.page/v1
  baseurl_source: declared
  description: Quota and abuse-report surfaces.
  name: notepad.page Safety API
  slug: notepad-page-safety-api
- baseURL: https://api.notepad.page/v1
  baseurl_source: declared
  description: Explicit sharing and share-token management.
  name: notepad.page Sharing API
  slug: notepad-page-sharing-api
- baseURL: https://api.notepad.page/v1
  baseurl_source: declared
  description: Over-capacity queue enrollment (sign-up is normally instant).
  name: notepad.page Waitlist API
  slug: notepad-page-waitlist-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/notepad-page/capabilities/notepad-page-capability-edges.yml
  title: notepad.page Business Capability Map
  type: CapabilityMap
  url: capabilities/notepad-page-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/notepad-page/agentic-access/notepad-page-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/notepad-page-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/notepad-page/rules/notepad-page-rules.yml
  title: ''
  type: Spectral
  url: rules/notepad-page-rules.yml
- group: design
  href: https://artifacts.apis.io/notepad-page/json-ld/notepad-page-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/notepad-page-context.jsonld
- group: design
  href: https://artifacts.apis.io/notepad-page/vocabulary/notepad-page-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/notepad-page-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/notepad-page/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/notepad-page/data-model/notepad-page-data-model.yml
  title: ''
  type: DataModel
  url: data-model/notepad-page-data-model.yml
- group: auth
  href: https://artifacts.apis.io/notepad-page/authentication/notepad-page-authentication.yml
  title: ''
  type: Authentication
  url: authentication/notepad-page-authentication.yml
- group: design
  href: https://artifacts.apis.io/notepad-page/errors/notepad-page-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/notepad-page-problem-types.yml
- group: design
  href: https://artifacts.apis.io/notepad-page/conformance/notepad-page-conformance.yml
  title: ''
  type: Conformance
  url: conformance/notepad-page-conformance.yml
- group: agent
  href: https://artifacts.apis.io/notepad-page/llms/notepad-page-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/notepad-page-llms.txt
- group: other
  href: https://artifacts.apis.io/notepad-page/a2a/notepad-page-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/notepad-page-a2a.yml
- group: agent
  href: https://artifacts.apis.io/notepad-page/well-known/notepad-page-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/notepad-page-well-known.yml
- group: other
  href: https://artifacts.apis.io/notepad-page/hosts/notepad-page-hosts.yml
  title: ''
  type: Hosts
  url: hosts/notepad-page-hosts.yml
- group: other
  href: https://artifacts.apis.io/notepad-page/vendors/notepad-page-vendors.yml
  title: ''
  type: Vendors
  url: vendors/notepad-page-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://notepad.page/signin
- group: start
  title: ''
  type: GettingStarted
  url: https://notepad.page/llms-full.txt
- group: docs
  title: ''
  type: APIReference
  url: https://notepad.page/developers
- group: auth
  href: https://artifacts.apis.io/notepad-page/security/notepad-page-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/notepad-page-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://notepad.page/
- group: docs
  title: ''
  type: Documentation
  url: https://notepad.page/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://notepad.page/uses
- group: docs
  title: ''
  type: Documentation
  url: https://notepad.page/compare
- group: docs
  title: ''
  type: Documentation
  url: https://notepad.page/what-is-notepad-page
- group: docs
  title: ''
  type: Documentation
  url: https://notepad.page/publish-from-claude-chatgpt-grok
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://notepad.page/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://notepad.page/terms
- group: other
  title: ''
  type: CookiesPolicy
  url: https://notepad.page/cookies
- group: operate
  title: ''
  type: Support
  url: https://notepad.page/support
- group: agent
  title: ''
  type: llms
  url: https://notepad.page/llms.txt
- group: docs
  title: ''
  type: OpenAPI
  url: https://notepad.page/openapi.json
- group: agent
  title: ''
  type: MCP
  url: https://mcp.notepad.page
- group: operate
  title: ''
  type: Contact
  url: https://notepad.page/contact
created: '2026-11-19'
description: notepad.page is an AI‑powered visual page builder that lets users create, customize and share interactive web pages without coding. It offers free hobby tier with up to 10 pages and paid Pro tier with unlimited pages, media storage, and advanced sharing controls. Backed by Jamaedge Group, Inc., the service emphasizes privacy—pages are private by default—and integrates with AI models like Claude and ChatGPT. Users can build recipe boxes, trip planners, budgets, and more, leveraging AI to generate content and layout.
image: https://notepad.page/og.png?v=3
json_schemas:
- name: OpenApiDocument
  property_count: 7
  slug: notepad-page-open-api-document
- name: PageMetadata
  property_count: 25
  slug: notepad-page-page-metadata
- name: Quota
  property_count: 6
  slug: notepad-page-quota
- name: RecallHit
  property_count: 18
  slug: notepad-page-recall-hit
- name: ShareInventoryRow
  property_count: 13
  slug: notepad-page-share-inventory-row
- name: ShareResponse
  property_count: 0
  slug: notepad-page-share-response
jsonld:
- class_count: 9
  name: Notepad Page Context
  property_count: 63
  slug: notepad-page-context
layout: provider
modified: '2026-11-19'
name: notepad.page
nav: Providers
network: true
overview: 'notepad.page publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Agent Tokens API, Discovery API, Memory API, and 4 more. Tagged areas include Artificial Intelligence, Visual-Page-Builder, Privacy, Free Tier, and Software-as-a-Service.


  The notepad.page catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  notepad.page''s developer surface includes authentication, getting-started guide, API reference, documentation, support, and 28 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: notepad.page API Rules
  rule_count: 58
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 11
  slug: notepad-page-rules
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 43.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.87
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 69.1
    developer_ergonomics: 45.9
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: notepad.page Authentication
  slug: notepad-page-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: notepad.page Domain Security
  slug: notepad-page-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: notepad-page-create-and-list-agent-tokens
  slug: notepad-page-create-and-list-agent-tokens
  url: https://artifacts.apis.io/notepad-page/skills/notepad-page-create-and-list-agent-tokens.md
- name: notepad-page-publish-page
  slug: notepad-page-publish-page
  url: https://artifacts.apis.io/notepad-page/skills/notepad-page-publish-page.md
- name: notepad-page-safety-report-appeal
  slug: notepad-page-safety-report-appeal
  url: https://artifacts.apis.io/notepad-page/skills/notepad-page-safety-report-appeal.md
- name: notepad-page-share-page
  slug: notepad-page-share-page
  url: https://artifacts.apis.io/notepad-page/skills/notepad-page-share-page.md
slug: notepad-page
tags:
- Artificial Intelligence
- Visual-Page-Builder
- Privacy
- Free Tier
- Software-as-a-Service
website: https://notepad.page/
---
