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
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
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
  score: 27.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: TruckSmarter Agentic Access
  operation_count: 2
  slug: trucksmarter-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.trucksmarter.com
  baseurl_source: declared
  description: Post, update, and remove freight loads on the TruckSmarter load board.
  name: TruckSmarter Loads API
  slug: trucksmarter-loads-api
arazzos:
- description: Post a batch of freight loads to the TruckSmarter load board via the partner Load Posting API, then remove them by loadId once they are covered or cancelled.
  name: Post loads to TruckSmarter and remove them once covered
  slug: trucksmarter-post-and-remove-loads
artifact_total: 8
collections:
- collection_type: open
  name: TruckSmarter Load Posting Loads API
  slug: open-trucksmarter-loads-api
common:
- group: other
  href: https://artifacts.apis.io/trucksmarter/overlays/trucksmarter-load-posting-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/trucksmarter-load-posting-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.trucksmarter.com/
- group: docs
  title: ''
  type: Documentation
  url: https://trucksmarter.notion.site/TruckSmarter-API-Load-Posting-Documentation-2014aa4e9bc580fe80cfe87e18516dea
- group: docs
  title: ''
  type: APIReference
  url: https://trucksmarter.notion.site/TruckSmarter-API-Load-Posting-Documentation-2014aa4e9bc580fe80cfe87e18516dea
- group: operate
  title: ''
  type: Support
  url: https://help.trucksmarter.com/
- group: company
  title: ''
  type: Blog
  url: https://www.trucksmarter.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trucksmarter.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trucksmarter.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trucksmarter.com/legal/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://app.trucksmarter.com/auth/signup
- group: start
  title: ''
  type: Login
  url: https://app.trucksmarter.com/auth/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TruckSmarter
- group: auth
  href: https://artifacts.apis.io/trucksmarter/authentication/trucksmarter-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trucksmarter-authentication.yml
- group: agent
  href: https://artifacts.apis.io/trucksmarter/llms/trucksmarter-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trucksmarter-llms.txt
- group: agent
  href: https://artifacts.apis.io/trucksmarter/mcp/trucksmarter-mcp.yml
  title: TruckSmarter MCP server (candidate, derived — none published)
  type: X-MCPServerCandidate
  url: mcp/trucksmarter-mcp.yml
- group: design
  href: https://artifacts.apis.io/trucksmarter/conventions/trucksmarter-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trucksmarter-conventions.yml
- group: design
  href: https://artifacts.apis.io/trucksmarter/conventions/trucksmarter-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/trucksmarter-conventions.yml
- group: design
  href: https://artifacts.apis.io/trucksmarter/errors/trucksmarter-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trucksmarter-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trucksmarter/data-model/trucksmarter-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trucksmarter-data-model.yml
- group: design
  href: https://artifacts.apis.io/trucksmarter/conformance/trucksmarter-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trucksmarter-conformance.yml
- group: design
  href: https://artifacts.apis.io/trucksmarter/lifecycle/trucksmarter-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trucksmarter-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/trucksmarter/packages/trucksmarter-packages.yml
  title: ''
  type: Packages
  url: packages/trucksmarter-packages.yml
- group: agent
  href: https://artifacts.apis.io/trucksmarter/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trucksmarter/arazzo/trucksmarter-post-and-remove-loads.yml
  title: Post loads to TruckSmarter and remove them once covered
  type: Arazzo
  url: arazzo/trucksmarter-post-and-remove-loads.yml
- group: agent
  href: https://artifacts.apis.io/trucksmarter/agentic-access/trucksmarter-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trucksmarter-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/trucksmarter/security/trucksmarter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trucksmarter-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/trucksmarter/terms/trucksmarter-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trucksmarter-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trucksmarter/privacy/trucksmarter-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trucksmarter-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/trucksmarter/eligibility/trucksmarter-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/trucksmarter-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/trucksmarter/ai-preferences/trucksmarter-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/trucksmarter-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/trucksmarter/data-license/trucksmarter-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/trucksmarter-data-license.yml
created: '2026-07-17'
description: TruckSmarter is a free load board and AI dispatch platform for truck drivers and owner operators, surfacing 100K+ daily available loads with no subscription fees, alongside fuel savings and factoring services and a chat-based AI dispatcher (Dispatch). Brokers post loads and book carriers through a broker portal, CSV/Excel upload, or the partner Load Posting API, which lets partners programmatically create, update, and remove freight loads using a Bearer API key.
image: https://framerusercontent.com/images/NWzlselGeh333d7PEqt7C8Ap9Mg.png
layout: provider
modified: '2026-07-21'
name: TruckSmarter
nav: Providers
network: true
overview: 'TruckSmarter publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Loads API. Tagged areas include Trucking, Freight, Logistics, Load Board, and Transportation.


  The TruckSmarter catalog on APIs.io includes 1 Spectral governance ruleset.


  TruckSmarter''s developer surface includes documentation, API reference, support, engineering blog, pricing, signup flow, authentication, and 24 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: TruckSmarter API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: trucksmarter-rules
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.34
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 16.5
    developer_ergonomics: 28.5
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 30.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/trucksmarter/trucksmarter-2026-08-17T082446.png
security:
- kind: authentication
  name: TruckSmarter Authentication
  slug: trucksmarter-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: TruckSmarter Domain Security
  slug: trucksmarter-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: Post and manage loads on TruckSmarter
  slug: trucksmarter-post-and-manage-loads
  url: https://artifacts.apis.io/trucksmarter/skills/trucksmarter-post-and-manage-loads.md
slug: trucksmarter
tags:
- Trucking
- Freight
- Logistics
- Load Board
- Transportation
- Dispatch
- Fuel
- Factoring
website: https://www.trucksmarter.com/
---
