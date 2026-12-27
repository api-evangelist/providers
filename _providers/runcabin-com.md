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
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
  score: 43.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 0
  name: RunCabin Agentic Access
  operation_count: 74
  slug: runcabin-com-agentic-access
  summary_line: 74 operations · 41 acting
api_count: 2
apis:
- baseURL: https://dev.runcabin.com
  baseurl_source: declared
  description: The AgentApi API from RunCabin — 28 operation(s) for agentapi.
  name: RunCabin Agent API
  slug: runcabin-com-agentapi-api
- baseURL: https://dev.runcabin.com
  baseurl_source: declared
  description: The AgentLogin API from RunCabin — 2 operation(s) for agentlogin.
  name: RunCabin Agent Login API
  slug: runcabin-com-agentlogin-api
- baseURL: https://dev.runcabin.com
  baseurl_source: declared
  description: The AgentPlanApi API from RunCabin — 1 operation(s) for agentplanapi.
  name: RunCabin Agent Plan API
  slug: runcabin-com-agentplanapi-api
- baseURL: https://dev.runcabin.com
  baseurl_source: declared
  description: The AgentPortApi API from RunCabin — 2 operation(s) for agentportapi.
  name: RunCabin Agent Port API
  slug: runcabin-com-agentportapi-api
- baseURL: https://dev.runcabin.com
  baseurl_source: declared
  description: The InstantPublish API from RunCabin — 1 operation(s) for instantpublish.
  name: RunCabin Instant Publish API
  slug: runcabin-com-instantpublish-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/runcabin-com/agentic-access/runcabin-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/runcabin-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/runcabin-com/plans/runcabin-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/runcabin-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/runcabin-com/rules/runcabin-com-rules.yml
  title: ''
  type: Spectral
  url: rules/runcabin-com-rules.yml
- group: design
  href: https://artifacts.apis.io/runcabin-com/json-ld/runcabin-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/runcabin-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/runcabin-com/vocabulary/runcabin-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/runcabin-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/runcabin-com/data-model/runcabin-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/runcabin-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://runcabin.com/security
- group: design
  href: https://artifacts.apis.io/runcabin-com/conformance/runcabin-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/runcabin-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/runcabin-com/llms/runcabin-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/runcabin-com-llms.txt
- group: other
  href: https://artifacts.apis.io/runcabin-com/a2a/runcabin-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/runcabin-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/runcabin-com/well-known/runcabin-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/runcabin-com-security.txt
- group: auth
  href: https://artifacts.apis.io/runcabin-com/well-known/runcabin-com-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/runcabin-com-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/runcabin-com/well-known/runcabin-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/runcabin-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/runcabin-com/hosts/runcabin-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/runcabin-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://runcabin.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://runcabin.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://runcabin.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.runcabin.com/
- group: docs
  title: ''
  type: APIReference
  url: https://dev.runcabin.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/runcabin-com/authentication/runcabin-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/runcabin-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/runcabin-com/security/runcabin-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/runcabin-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/runcabin-com/security/runcabin-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runcabin-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://runcabin.com/
created: '2026-11-24'
description: RunCabin builds custom websites for local small businesses such as contractors, painters, assisted living homes, home care agencies, and auto repair shops. Using an AI‑driven planner combined with professional web developers, they create compliant, SEO‑friendly sites on the client’s own domain. Pricing starts at $499 for a build and $39.99 per month for hosting and maintenance, with an optional free AI builder for DIY customers.
image: https://runcabin.com/og-image-v4.png
json_schemas:
- name: AttachDomainRequest
  property_count: 4
  slug: runcabin-com-attach-domain-request
- name: EditRequest
  property_count: 4
  slug: runcabin-com-edit-request
- name: FeedbackRequest
  property_count: 6
  slug: runcabin-com-feedback-request
- name: InstantRequest
  property_count: 4
  slug: runcabin-com-instant-request
- name: PhotoRequestBody
  property_count: 3
  slug: runcabin-com-photo-request-body
- name: PlanRequest
  property_count: 5
  slug: runcabin-com-plan-request
jsonld:
- class_count: 19
  name: Runcabin Com Context
  property_count: 45
  slug: runcabin-com-context
layout: provider
modified: '2026-11-24'
name: RunCabin
nav: Providers
network: true
overview: 'RunCabin publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Agent API, Agent Login API, Agent Plan API, and 2 more. Tagged areas include Small Business, Web Development, AI Builder, Software-as-a-Service, and Marketing.


  The RunCabin catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RunCabin''s developer surface includes engineering blog, documentation, API reference, authentication, and 19 more developer resources.'
plans:
- name: RunCabin Plans Pricing
  plan_count: 4
  slug: runcabin-com-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: RunCabin API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: runcabin-com-rules
score:
  band: developing
  composite: 44.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.66
  coverage:
    artifact_dirs: 21
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 64.7
    developer_ergonomics: 30.2
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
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
    applies: true
    score: 0.0
security:
- kind: authentication
  name: RunCabin Authentication
  slug: runcabin-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: RunCabin Domain Security
  slug: runcabin-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: RunCabin Vulnerability Disclosure
  slug: runcabin-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: runcabin-com
tags:
- Small Business
- Web Development
- AI Builder
- Software-as-a-Service
- Marketing
website: https://runcabin.com/
---
