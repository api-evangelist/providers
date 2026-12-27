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
    markdown_negotiation: true
    mcp_registry_listing: listed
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: poof-bg Agentic Access
  operation_count: 3
  slug: poof-bg-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.poof.bg/v1
  baseurl_source: declared
  description: Account and billing information
  name: poof-bg Account API
  phrasing_intents:
  - id: getMe
    intent: Get my account info and plan
    question: Which plan am I on and how many credits do I have left?
  phrasing_ops: 1
  slug: poof-bg-account-api
- baseURL: https://api.poof.bg/v1
  baseurl_source: declared
  description: Background removal for images and video, and the jobs that video processing creates
  name: poof-bg Background Removal API
  phrasing_intents:
  - id: removeBackground
    intent: Remove the background from an image or video
    question: How do I remove the background from a product photo so it can be used on a transparent background?
  - id: getJob
    intent: Check the status of a background-removed video
    question: Has my background-removed video finished processing yet?
  phrasing_ops: 2
  slug: poof-bg-background-removal-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/poof-bg/capabilities/poof-bg-capability-edges.yml
  title: poof-bg Business Capability Map
  type: CapabilityMap
  url: capabilities/poof-bg-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/poof-bg/agentic-access/poof-bg-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/poof-bg-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/poof-bg/plans/poof-bg-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/poof-bg-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/poof-bg/rules/poof-bg-rules.yml
  title: ''
  type: Spectral
  url: rules/poof-bg-rules.yml
- group: design
  href: https://artifacts.apis.io/poof-bg/json-ld/poof-bg-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/poof-bg-context.jsonld
- group: design
  href: https://artifacts.apis.io/poof-bg/vocabulary/poof-bg-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/poof-bg-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/poof-bg/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/poof-bg/data-model/poof-bg-data-model.yml
  title: ''
  type: DataModel
  url: data-model/poof-bg-data-model.yml
- group: operate
  href: https://artifacts.apis.io/poof-bg/changelog/poof-bg-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/poof-bg-changelog.yml
- group: auth
  href: https://artifacts.apis.io/poof-bg/authentication/poof-bg-authentication.yml
  title: ''
  type: Authentication
  url: authentication/poof-bg-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.poof.bg
- group: design
  href: https://artifacts.apis.io/poof-bg/lifecycle/poof-bg-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/poof-bg-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/poof-bg/errors/poof-bg-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/poof-bg-problem-types.yml
- group: design
  href: https://artifacts.apis.io/poof-bg/conformance/poof-bg-conformance.yml
  title: ''
  type: Conformance
  url: conformance/poof-bg-conformance.yml
- group: agent
  href: https://artifacts.apis.io/poof-bg/llms/poof-bg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/poof-bg-llms.txt
- group: other
  href: https://artifacts.apis.io/poof-bg/a2a/poof-bg-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/poof-bg-a2a.yml
- group: agent
  href: https://artifacts.apis.io/poof-bg/mcp/poof-bg-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/poof-bg-mcp.yml
- group: agent
  href: https://artifacts.apis.io/poof-bg/well-known/poof-bg-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/poof-bg-well-known.yml
- group: other
  href: https://artifacts.apis.io/poof-bg/hosts/poof-bg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/poof-bg-hosts.yml
- group: other
  href: https://artifacts.apis.io/poof-bg/vendors/poof-bg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/poof-bg-vendors.yml
- group: build
  href: https://artifacts.apis.io/poof-bg/packages/poof-bg-packages.yml
  title: ''
  type: SDKs
  url: packages/poof-bg-packages.yml
- group: build
  href: https://artifacts.apis.io/poof-bg/packages/poof-bg-packages.yml
  title: ''
  type: Packages
  url: packages/poof-bg-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://poof.bg/terms
- group: start
  title: ''
  type: SignUp
  url: https://dash.poof.bg/auth/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://poof.bg/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/poof-bg
- group: operate
  title: ''
  type: ChangeLog
  url: https://feedback.poof.bg/changelog
- group: company
  title: ''
  type: Blog
  url: https://poof.bg/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.poof.bg/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.poof.bg/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.poof.bg\
- group: auth
  href: https://artifacts.apis.io/poof-bg/security/poof-bg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/poof-bg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://poof.bg/
- group: docs
  title: ''
  type: APIReference
  url: https://api.poof.bg/v1/
- group: commercial
  title: ''
  type: Pricing
  url: https://poof.bg/pricing
- group: commercial
  href: https://artifacts.apis.io/poof-bg/terms/poof-bg-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/poof-bg-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/poof-bg/privacy/poof-bg-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/poof-bg-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/poof-bg/eligibility/poof-bg-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/poof-bg-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/poof-bg/ai-preferences/poof-bg-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/poof-bg-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/poof-bg/data-license/poof-bg-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/poof-bg-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.poof.bg/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.poof.bg/.well-known/skills/index.json
created: '2026-10-31'
description: Poof provides a fast, GPU‑accelerated background removal API for images and videos. Developers can send a single request to remove backgrounds from photos, product images, GIFs, or video clips, receiving transparent PNG, WebP, WebM or MOV outputs. Plans start at $0.002 per image with 100 free credits monthly, and volume discounts are available. The service emphasizes low latency, high accuracy for hair, fur and complex edges, and offers bulk batch processing for large workloads.
finops:
- has_sources: true
  method: derived
  name: poof-bg Finops
  primary_unit: ''
  service_category: ''
  slug: poof-bg-finops
  template: true
image: https://poof.bg/favicon.ico
json_schemas:
- name: AccountInfo
  property_count: 5
  slug: poof-bg-account-info
- name: Job
  property_count: 19
  slug: poof-bg-job
jsonld:
- class_count: 3
  name: Poof Bg Context
  property_count: 29
  slug: poof-bg-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.poof.bg.
  name: poof-bg MCP Server
  slug: poof-bg-mcp-yml
modified: '2026-10-31'
name: poof-bg
nav: Providers
network: true
overview: 'poof-bg publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Account API and Background Removal API. Tagged areas include Company, Background Removal, Image Processing, and Video Processing.


  The poof-bg catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  poof-bg''s developer surface includes changelog, authentication, signup flow, engineering blog, getting-started guide, documentation, API reference, and 35 more developer resources.'
plans:
- name: poof-bg Plans Pricing
  plan_count: 5
  slug: poof-bg-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: poof-bg Rate Limits
  slug: poof-bg-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: poof-bg API Rules
  rule_count: 67
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 2
  slug: poof-bg-rules
score:
  band: strong
  composite: 56.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.65
  coverage:
    artifact_dirs: 47
    catalog_earned: 63.2
    catalog_earned_first_party: 12.0
    catalog_gap: 51.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 70.6
    developer_ergonomics: 51.7
    discoverability: 66.7
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/poof-bg/poof-bg-2026-11-03T141402.png
security:
- kind: authentication
  name: poof-bg Authentication
  slug: poof-bg-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: poof-bg Domain Security
  slug: poof-bg-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: remove-background
  slug: poof-bg-remove-background
  url: https://artifacts.apis.io/poof-bg/skills/poof-bg-remove-background.md
slug: poof-bg
tags:
- Company
- Background Removal
- Image Processing
- Video Processing
website: https://poof.bg/
---
