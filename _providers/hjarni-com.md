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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: Hjarni Agentic Access
  operation_count: 46
  slug: hjarni-com-agentic-access
  summary_line: 46 operations · 28 acting
api_count: 1
apis:
- baseURL: https://hjarni.com/api/v1
  baseurl_source: declared
  description: Folders (containers) that hold notes and other folders, and their AI instructions.
  name: Hjarni Containers API
  slug: hjarni-com-containers-api
- baseURL: https://hjarni.com/api/v1
  baseurl_source: declared
  description: Counts and recent notes, in one call.
  name: Hjarni Dashboard API
  slug: hjarni-com-dashboard-api
- baseURL: https://hjarni.com/api/v1
  baseurl_source: declared
  description: Attaching files to notes.
  name: Hjarni Files API
  slug: hjarni-com-files-api
- baseURL: https://hjarni.com/api/v1
  baseurl_source: declared
  description: The account and the token making the request.
  name: Hjarni Me API
  slug: hjarni-com-me-api
- baseURL: https://hjarni.com/api/v1
  baseurl_source: declared
  description: Markdown notes, their links, revision history and Trash.
  name: Hjarni Notes API
  slug: hjarni-com-notes-api
- baseURL: https://hjarni.com/api/v1
  baseurl_source: declared
  description: Full-text search over notes.
  name: Hjarni Search API
  slug: hjarni-com-search-api
- baseURL: https://hjarni.com/api/v1
  baseurl_source: declared
  description: Tags that label notes across folders.
  name: Hjarni Tags API
  slug: hjarni-com-tags-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/hjarni-com/agentic-access/hjarni-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hjarni-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/hjarni-com/plans/hjarni-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hjarni-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hjarni-com/rules/hjarni-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hjarni-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hjarni-com/json-ld/hjarni-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hjarni-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/hjarni-com/vocabulary/hjarni-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hjarni-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hjarni-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hjarni-com/data-model/hjarni-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hjarni-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/hjarni-com/conventions/hjarni-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hjarni-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://hjarni.com/security
- group: auth
  href: https://artifacts.apis.io/hjarni-com/authentication/hjarni-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hjarni-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/hjarni-com/errors/hjarni-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hjarni-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hjarni-com/conformance/hjarni-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hjarni-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hjarni-com/llms/hjarni-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hjarni-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/hjarni-com/well-known/hjarni-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hjarni-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hjarni-com/hosts/hjarni-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hjarni-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hjarni-com/vendors/hjarni-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hjarni-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hjarni.com/terms
- group: operate
  title: ''
  type: Support
  url: https://hjarni.com/use-cases/support
- group: auth
  title: ''
  type: Security
  url: https://hjarni.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hjarni.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://hjarni.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hjarni.com/use-cases/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://hjarni.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://hjarni.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://hjarni.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://hjarni.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://hjarni.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/hjarni-com/security/hjarni-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hjarni-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hjarni-com/security/hjarni-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hjarni-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hjarni-com/security/hjarni-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hjarni-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hjarni.com/
created: '2026-11-11'
description: Hjarni provides a long‑term memory platform for AI assistants like ChatGPT and Claude. It offers a Markdown knowledge base where users can store notes, organize them with tags and containers, and export or import data. The service includes an official MCP server, API reference, and integrations with popular tools, enabling persistent context for conversational AI.
image: https://hjarni.com/og/og-home.png?v=46bb97ac
json_schemas:
- name: Container
  property_count: 15
  slug: hjarni-com-container
- name: Dashboard
  property_count: 6
  slug: hjarni-com-dashboard
- name: Me
  property_count: 6
  slug: hjarni-com-me
- name: NoteSummary
  property_count: 19
  slug: hjarni-com-note-summary
- name: Revision
  property_count: 11
  slug: hjarni-com-revision
- name: TrashedNote
  property_count: 22
  slug: hjarni-com-trashed-note
jsonld:
- class_count: 29
  name: Hjarni Com Context
  property_count: 113
  slug: hjarni-com-context
layout: provider
modified: '2026-11-11'
name: Hjarni
nav: Providers
network: true
overview: 'Hjarni publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Containers API, Dashboard API, Files API, and 4 more. Tagged areas include Company, Artificial Intelligence, Memory, Knowledge Base, and Integration.


  The Hjarni catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hjarni''s developer surface includes authentication, support, documentation, changelog, engineering blog, pricing, getting-started guide, and 24 more developer resources.'
plans:
- name: Hjarni Plans Pricing
  plan_count: 3
  slug: hjarni-com-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Hjarni API Rules
  rule_count: 66
  severity_counts:
    error: 57
    hint: 0
    info: 2
    warn: 7
  slug: hjarni-com-rules
score:
  band: strong
  composite: 59.6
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
    base: 57.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.55
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 80.9
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.6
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
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hjarni-com/hjarni-com-2026-12-08T214815.png
security:
- kind: authentication
  name: Hjarni Authentication
  slug: hjarni-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Hjarni Domain Security
  slug: hjarni-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hjarni Vulnerability Disclosure
  slug: hjarni-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Hjarni Trust Center
  slug: hjarni-com-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
skill_count: 3
skills:
- name: hjarni-com-create-and-retrieve-note
  slug: hjarni-com-create-and-retrieve-note
  url: https://artifacts.apis.io/hjarni-com/skills/hjarni-com-create-and-retrieve-note.md
- name: hjarni-com-create-container
  slug: hjarni-com-create-container
  url: https://artifacts.apis.io/hjarni-com/skills/hjarni-com-create-container.md
- name: hjarni-com-create-tag
  slug: hjarni-com-create-tag
  url: https://artifacts.apis.io/hjarni-com/skills/hjarni-com-create-tag.md
slug: hjarni-com
tags:
- Company
- Artificial Intelligence
- Memory
- Knowledge Base
- Integration
website: https://hjarni.com/
---
