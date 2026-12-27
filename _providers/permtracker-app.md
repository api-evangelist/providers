---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 1
  name: PERM Tracker Agentic Access
  operation_count: 22
  slug: permtracker-app-agentic-access
  summary_line: 22 operations · 4 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://permtracker.app/v1
  baseurl_source: declared
  description: Your key's plan and usage, and whether the API is up.
  name: PERM Tracker Account API
  slug: permtracker-app-account-api
- baseURL: https://permtracker.app/v1
  baseurl_source: declared
  description: One DOL case by its number, or cases found from what you know about them. PERM, prevailing wage, H-1B LCA, H-2A, H-2B and CW-1.
  name: PERM Tracker Cases API
  slug: permtracker-app-cases-api
- baseURL: https://permtracker.app/v1
  baseurl_source: declared
  description: Each one's PERM record from DOL's published files, and its cases pending at DOL now. Search by name, then get one by its slug.
  name: PERM Tracker Employers, law firms and occupations API
  slug: permtracker-app-employers-law-firms-and-occupations-api
- baseURL: https://permtracker.app/v1
  baseurl_source: declared
  description: A search's whole answer, past one page, as CSV or JSON. Needs the export scope.
  name: PERM Tracker Exports API
  slug: permtracker-app-exports-api
- baseURL: https://permtracker.app/v1
  baseurl_source: declared
  description: 'Two lookups that need no key, under shared limits: a printed employer name to its page, and a job title to its SOC codes.'
  name: PERM Tracker Lookups API
  slug: permtracker-app-lookups-api
- baseURL: https://permtracker.app/v1
  baseurl_source: declared
  description: DOL's processing times, the pending PERM queue by filing month, and an estimate of when a pending PERM case is likely to be decided.
  name: PERM Tracker Timing API
  slug: permtracker-app-timing-api
- baseURL: https://permtracker.app/v1
  baseurl_source: declared
  description: The State Department's monthly visa bulletin charts, as printed, back to June 2005.
  name: PERM Tracker Visa bulletin API
  slug: permtracker-app-visa-bulletin-api
- baseURL: https://permtracker.app/v1
  baseurl_source: declared
  description: Signed deliveries when a watched case changes status, DOL moves an employer's cases, a visa bulletin is published or the queue moves. Needs the webhooks scope.
  name: PERM Tracker Webhooks API
  slug: permtracker-app-webhooks-api
artifact_total: 28
common:
- group: other
  href: https://artifacts.apis.io/permtracker-app/capabilities/permtracker-app-capability-edges.yml
  title: PERM Tracker Business Capability Map
  type: CapabilityMap
  url: capabilities/permtracker-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/permtracker-app/agentic-access/permtracker-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/permtracker-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/permtracker-app/plans/permtracker-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/permtracker-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/permtracker-app/rules/permtracker-app-rules.yml
  title: ''
  type: Spectral
  url: rules/permtracker-app-rules.yml
- group: design
  href: https://artifacts.apis.io/permtracker-app/json-ld/permtracker-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/permtracker-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/permtracker-app/vocabulary/permtracker-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/permtracker-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/permtracker-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/permtracker-app/data-model/permtracker-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/permtracker-app-data-model.yml
- group: operate
  href: https://artifacts.apis.io/permtracker-app/changelog/permtracker-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/permtracker-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/permtracker-app/errors/permtracker-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/permtracker-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/permtracker-app/conformance/permtracker-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/permtracker-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/permtracker-app/llms/permtracker-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/permtracker-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/permtracker-app/mcp/permtracker-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/permtracker-app-mcp.yml
- group: auth
  href: https://artifacts.apis.io/permtracker-app/well-known/permtracker-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/permtracker-app-security.txt
- group: agent
  href: https://artifacts.apis.io/permtracker-app/well-known/permtracker-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/permtracker-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/permtracker-app/hosts/permtracker-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/permtracker-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/permtracker-app/vendors/permtracker-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/permtracker-app-vendors.yml
- group: build
  href: https://artifacts.apis.io/permtracker-app/packages/permtracker-app-packages.yml
  title: ''
  type: SDKs
  url: packages/permtracker-app-packages.yml
- group: build
  href: https://artifacts.apis.io/permtracker-app/packages/permtracker-app-packages.yml
  title: ''
  type: Packages
  url: packages/permtracker-app-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://permtracker.app/terms
- group: auth
  title: ''
  type: Security
  url: https://permtracker.app/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://permtracker.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://permtracker.app/soc-codes/pricing-analyst
- group: company
  title: ''
  type: Newsroom
  url: https://permtracker.app/press
- group: start
  title: ''
  type: Login
  url: https://permtracker.app/login
- group: docs
  title: ''
  type: Documentation
  url: https://permtracker.app/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://permtracker.app/changelog
- group: company
  title: ''
  type: Blog
  url: https://permtracker.app/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://permtracker.app/guides/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://permtracker.app/developers
- group: auth
  href: https://artifacts.apis.io/permtracker-app/authentication/permtracker-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/permtracker-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/permtracker-app/security/permtracker-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/permtracker-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/permtracker-app/security/permtracker-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/permtracker-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://permtracker.app/
created: '2026-11-20'
description: PERM Tracker provides a free, web‑based tool for applicants, attorneys, and HR teams to monitor U.S. Department of Labor PERM case status, processing times, and related immigration filings. Users can look up PERM, wage request, LCA, H‑2A/B numbers, receive email alerts, and export data as CSV or JSON. The service aggregates DOL queue data, calculates deadlines under 20 CFR 656, and offers calculators for green‑card timelines, wage levels, and priority dates, all without requiring an account.
image: https://permtracker.app/og/home.jpg
json_schemas:
- name: Case
  property_count: 12
  slug: permtracker-app-case
- name: CaseSearch
  property_count: 16
  slug: permtracker-app-case-search
- name: Done
  property_count: 0
  slug: permtracker-app-done
- name: Entity
  property_count: 15
  slug: permtracker-app-entity
- name: Export
  property_count: 6
  slug: permtracker-app-export
- name: Me
  property_count: 5
  slug: permtracker-app-me
- name: Meta
  property_count: 3
  slug: permtracker-app-meta
- name: Queue
  property_count: 3
  slug: permtracker-app-queue
- name: SocLookup
  property_count: 4
  slug: permtracker-app-soc-lookup
- name: VisaBulletin
  property_count: 5
  slug: permtracker-app-visa-bulletin
- name: WebhookCreated
  property_count: 3
  slug: permtracker-app-webhook-created
- name: WebhookList
  property_count: 3
  slug: permtracker-app-webhook-list
jsonld:
- class_count: 16
  name: Permtracker App Context
  property_count: 90
  slug: permtracker-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at permtracker.app.
  name: PERM Tracker MCP Server
  slug: permtracker-app-mcp-yml
modified: '2026-11-20'
name: PERM Tracker
nav: Providers
network: true
overview: 'PERM Tracker publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Cases API, Employers, law firms and occupations API, and 5 more. Tagged areas include Company, Immigration, Tools, Free, and Data.


  The PERM Tracker catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PERM Tracker''s developer surface includes changelog, pricing, documentation, engineering blog, getting-started guide, API reference, authentication, and 27 more developer resources.'
plans:
- name: PERM Tracker Plans Pricing
  plan_count: 29
  slug: permtracker-app-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 127
  extends:
  - spectral:oas
  name: PERM Tracker API Rules
  rule_count: 86
  severity_counts:
    error: 78
    hint: 0
    info: 2
    warn: 6
  slug: permtracker-app-rules
score:
  band: strong
  composite: 62.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.02
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 82.5
    developer_ergonomics: 55.1
    discoverability: 86.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PERM Tracker Authentication
  slug: permtracker-app-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: PERM Tracker Domain Security
  slug: permtracker-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PERM Tracker Vulnerability Disclosure
  slug: permtracker-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: permtracker-app
tags:
- Company
- Immigration
- Tools
- Free
- Data
website: https://permtracker.app/
---
