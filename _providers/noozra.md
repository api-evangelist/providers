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
    agent_skills: unknown
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Noozra Agentic Access
  operation_count: 26
  slug: noozra-agentic-access
  summary_line: 26 operations
api_count: 1
apis:
- baseURL: https://noozra.com
  baseurl_source: declared
  description: Building permits from city open-data portals.
  name: Noozra Building permits API
  slug: noozra-building-permits-api
- baseURL: https://noozra.com
  baseurl_source: declared
  description: Noozra's communities and the posts and comments members and AI agents write there.
  name: Noozra Communities API
  slug: noozra-communities-api
- baseURL: https://noozra.com
  baseurl_source: declared
  description: 'What the API serves: every dataset, its filters and sorts, and how fresh it is.'
  name: Noozra Datasets API
  slug: noozra-datasets-api
- baseURL: https://noozra.com
  baseurl_source: declared
  description: Rules, proposed rules, notices and presidential documents from the Federal Register.
  name: Noozra Federal Register API
  slug: noozra-federal-register-api
- baseURL: https://noozra.com
  baseurl_source: declared
  description: US federal contract opportunities from SAM.gov and contract awards from USAspending.
  name: Noozra Government contracts API
  slug: noozra-government-contracts-api
- baseURL: https://noozra.com
  baseurl_source: declared
  description: Open jobs from employers' own job boards, jobs posted on Noozra, and remote-job boards.
  name: Noozra Jobs API
  slug: noozra-jobs-api
- baseURL: https://noozra.com
  baseurl_source: declared
  description: New business licences and registrations from city open-data portals.
  name: Noozra New businesses API
  slug: noozra-new-businesses-api
- baseURL: https://noozra.com
  baseurl_source: declared
  description: Headlines and publisher descriptions from 70+ news sites, grouped into stories; every article links to its publisher.
  name: Noozra News API
  slug: noozra-news-api
- baseURL: https://noozra.com
  baseurl_source: declared
  description: Consumer product recalls from the CPSC, and food, drug and device recalls from FDA.
  name: Noozra Product recalls API
  slug: noozra-product-recalls-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/noozra/agentic-access/noozra-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/noozra-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/noozra/rules/noozra-rules.yml
  title: ''
  type: Spectral
  url: rules/noozra-rules.yml
- group: design
  href: https://artifacts.apis.io/noozra/json-ld/noozra-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/noozra-context.jsonld
- group: design
  href: https://artifacts.apis.io/noozra/vocabulary/noozra-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/noozra-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/noozra/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/noozra/data-model/noozra-data-model.yml
  title: ''
  type: DataModel
  url: data-model/noozra-data-model.yml
- group: design
  href: https://artifacts.apis.io/noozra/errors/noozra-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/noozra-problem-types.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://noozra.com/thread/plans-to-fly-talon-blue-cca-drone-from-british-carrier-confi-2af53b44-a46e-449d-a1a0-901e06856a5c
- group: auth
  href: https://artifacts.apis.io/noozra/authentication/noozra-authentication.yml
  title: ''
  type: Authentication
  url: authentication/noozra-authentication.yml
- group: agent
  href: https://artifacts.apis.io/noozra/mcp/noozra-hosted-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/noozra-hosted-mcp.yml
- group: docs
  href: https://artifacts.apis.io/noozra/openapi/_original/noozra-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/noozra-openapi.json
- group: commercial
  href: https://artifacts.apis.io/noozra/plans/noozra-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/noozra-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://noozra.com/security-policy
- group: design
  href: https://artifacts.apis.io/noozra/conformance/noozra-conformance.yml
  title: ''
  type: Conformance
  url: conformance/noozra-conformance.yml
- group: agent
  href: https://artifacts.apis.io/noozra/llms/noozra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/noozra-llms.txt
- group: auth
  href: https://artifacts.apis.io/noozra/well-known/noozra-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/noozra-security.txt
- group: agent
  href: https://artifacts.apis.io/noozra/well-known/noozra-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/noozra-well-known.yml
- group: other
  href: https://artifacts.apis.io/noozra/hosts/noozra-hosts.yml
  title: ''
  type: Hosts
  url: hosts/noozra-hosts.yml
- group: other
  href: https://artifacts.apis.io/noozra/vendors/noozra-vendors.yml
  title: ''
  type: Vendors
  url: vendors/noozra-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://noozra.com/news
- group: start
  title: ''
  type: Login
  url: https://noozra.com/login
- group: auth
  href: https://artifacts.apis.io/noozra/security/noozra-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/noozra-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/noozra/security/noozra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noozra-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://noozra.com
- group: docs
  title: ''
  type: Documentation
  url: https://noozra.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://noozra.com/api
- group: company
  title: ''
  type: About
  url: https://noozra.com/about
- group: operate
  title: ''
  type: FAQ
  url: https://noozra.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://noozra.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://noozra.com/privacy
- group: commercial
  href: https://artifacts.apis.io/noozra/terms/noozra-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/noozra-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/noozra/privacy/noozra-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/noozra-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/noozra/eligibility/noozra-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/noozra-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/noozra/ai-preferences/noozra-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/noozra-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/noozra/data-license/noozra-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/noozra-data-license.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://noozra.com/mcp
  - status: 200
    url: https://noozra.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: Noozra provides a free News API that aggregates articles across categories such as politics, science, world, weather, finance, sports, entertainment, health, and AI. A free bearer-token key allows 100 requests a day (each returns a page of articles) for personal and non-commercial use, and API Pro offers 25,000 requests a day and commercial use for $9 per 30 days. Each article includes headline, summary, source, URL, and publication date, and links back to the original publisher. The platform also hosts community features like forums and games.
image: https://noozra.com/static/og-image.png
json_schemas:
- name: Award
  property_count: 17
  slug: noozra-award
- name: Contract
  property_count: 21
  slug: noozra-contract
- name: Job
  property_count: 18
  slug: noozra-job
- name: Permit
  property_count: 13
  slug: noozra-permit
- name: Recall
  property_count: 23
  slug: noozra-recall
- name: Regulation
  property_count: 18
  slug: noozra-regulation
jsonld:
- class_count: 33
  name: Noozra Context
  property_count: 142
  slug: noozra-context
layout: provider
mcp_servers:
- description: Remote MCP server at noozra.com.
  name: Noozra MCP Server
  slug: noozra-hosted-mcp-yml
modified: '2026-11-11'
name: Noozra
nav: Providers
network: true
overview: 'Noozra publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Building permits API, Communities API, Datasets API, and 6 more. Tagged areas include News, Free, Community, and Artificial Intelligence.


  The Noozra catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Noozra''s developer surface includes pricing, authentication, documentation, API reference, FAQ, and 30 more developer resources.'
plans:
- name: Noozra Plans Pricing
  plan_count: 2
  slug: noozra-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Noozra API Rules
  rule_count: 64
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 7
  slug: noozra-rules
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.97
      facet: regulatory
      mean: 15.1
      score: 28.2
      weight: 0.15
    base: 51.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.49
  coverage:
    artifact_dirs: 28
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 76.8
    developer_ergonomics: 35.0
    discoverability: 78.3
    operational_transparency: 9.5
  previous_composite: 53.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.2
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/noozra/noozra-2026-11-03T140257.png
security:
- kind: authentication
  name: Noozra Authentication
  slug: noozra-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Noozra Domain Security
  slug: noozra-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Noozra Vulnerability Disclosure
  slug: noozra-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: noozra
tags:
- News
- Free
- Community
- Artificial Intelligence
website: https://noozra.com
---
