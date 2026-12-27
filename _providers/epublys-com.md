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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 10.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: EPUB/PDF ebook manipulation API offering merge, split, compress, convert, validate, and edit metadata. Free tier available, optional API key.
  name: Epublys API
  slug: epublys-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/epublys-com/plans/epublys-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/epublys-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/epublys-com/json-ld/epublys-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/epublys-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/epublys-com/vocabulary/epublys-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/epublys-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/epublys-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/epublys-com/data-model/epublys-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/epublys-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/epublys-com/security/epublys-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/epublys-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/epublys-com/conformance/epublys-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/epublys-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/epublys-com/llms/epublys-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/epublys-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/epublys-com/mcp/epublys-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/epublys-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/epublys-com/well-known/epublys-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/epublys-com-security.txt
- group: agent
  href: https://artifacts.apis.io/epublys-com/well-known/epublys-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/epublys-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/epublys-com/hosts/epublys-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/epublys-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/epublys-com/vendors/epublys-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/epublys-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://epublys.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://epublys.com/privacy
- group: start
  title: ''
  type: Login
  url: https://epublys.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://epublys.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://epublys.com/blog
- group: auth
  href: https://artifacts.apis.io/epublys-com/authentication/epublys-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/epublys-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/epublys-com/security/epublys-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/epublys-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/epublys-com/security/epublys-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epublys-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://epublys.com/
- group: docs
  title: ''
  type: Documentation
  url: https://epublys.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://epublys.com/pricing
- group: company
  title: ''
  type: About
  url: https://epublys.com/about
created: '2026-11-07'
description: Epublys provides a free online toolkit for EPUB ebook files, offering merge, split, compress, convert, edit, and validate functions directly in the browser. It runs on Cloudflare Workers with no file storage, ensuring privacy and speed. The service also offers a REST API and MCP server reference for developers to integrate EPUB processing into their applications using an API key.
image: https://epublys.com/og-image-v2.png
jsonld:
- class_count: 2
  name: Epublys Com Context
  property_count: 8
  slug: epublys-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at epublys.com.
  name: Epublys MCP Server
  slug: epublys-com-mcp-yml
modified: '2026-11-07'
name: Epublys
nav: Providers
network: true
overview: 'Epublys is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Tools, EPUB, Free, and Online.


  The Epublys catalog on APIs.io includes 1 JSON-LD context.


  Epublys'' developer surface includes changelog, engineering blog, authentication, documentation, pricing, and 20 more developer resources.'
plans:
- name: Epublys Plans Pricing
  plan_count: 2
  slug: epublys-com-plans-pricing
random_paper: 16
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 30.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.58
  coverage:
    artifact_dirs: 18
    catalog_earned: 51.3
    catalog_earned_first_party: 8.0
    catalog_gap: 63.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 8.3
    contract_quality: 7.9
    developer_ergonomics: 25.0
    discoverability: 85.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.6
  provenance:
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Epublys Authentication
  slug: epublys-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Epublys Domain Security
  slug: epublys-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Epublys Vulnerability Disclosure
  slug: epublys-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: epublys-com-operations
  slug: epublys-com-operations
  url: https://artifacts.apis.io/epublys-com/skills/epublys-com-operations.md
slug: epublys-com
tags:
- Company
- Tools
- EPUB
- Free
- Online
website: https://epublys.com/
---
