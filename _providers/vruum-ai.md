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
  band: agent-native
  dimensions:
    agent_card: conformant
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 72
  human_in_the_loop: 0
  name: Vruum Agentic Access
  operation_count: 126
  slug: vruum-ai-agentic-access
  summary_line: 126 operations · 72 acting
api_count: 1
apis:
- baseURL: https://api.vruum.ai
  baseurl_source: declared
  description: The analytics API from Vruum, for analytics.
  name: Vruum Analytics API
  slug: vruum-ai-analytics-api
- baseURL: https://api.vruum.ai
  baseurl_source: declared
  description: The deals API from Vruum, for deals.
  name: Vruum Deals API
  slug: vruum-ai-deals-api
- baseURL: https://api.vruum.ai
  baseurl_source: declared
  description: The facade API from Vruum, for facade.
  name: Vruum Facade API
  slug: vruum-ai-facade-api
- baseURL: https://api.vruum.ai
  baseurl_source: declared
  description: The intelligence API from Vruum, for intelligence.
  name: Vruum Intelligence API
  slug: vruum-ai-intelligence-api
- baseURL: https://api.vruum.ai
  baseurl_source: declared
  description: The marketing API from Vruum, for marketing.
  name: Vruum Marketing API
  slug: vruum-ai-marketing-api
- baseURL: https://api.vruum.ai
  baseurl_source: declared
  description: The network API from Vruum, for network.
  name: Vruum Network API
  slug: vruum-ai-network-api
- baseURL: https://api.vruum.ai
  baseurl_source: declared
  description: The outreach API from Vruum, for outreach.
  name: Vruum Outreach API
  slug: vruum-ai-outreach-api
- baseURL: https://api.vruum.ai
  baseurl_source: declared
  description: The people API from Vruum, for people.
  name: Vruum People API
  slug: vruum-ai-people-api
- baseURL: https://api.vruum.ai
  baseurl_source: declared
  description: The tasks API from Vruum, for tasks.
  name: Vruum Tasks API
  slug: vruum-ai-tasks-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/vruum-ai/capabilities/vruum-ai-capability-edges.yml
  title: Vruum Business Capability Map
  type: CapabilityMap
  url: capabilities/vruum-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vruum-ai/agentic-access/vruum-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vruum-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/vruum-ai/plans/vruum-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vruum-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vruum-ai/rules/vruum-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/vruum-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/vruum-ai/json-ld/vruum-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vruum-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/vruum-ai/vocabulary/vruum-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vruum-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vruum-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vruum-ai/data-model/vruum-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vruum-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/vruum-ai/conventions/vruum-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vruum-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/vruum-ai/conventions/vruum-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vruum-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/vruum-ai/errors/vruum-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vruum-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vruum-ai/conformance/vruum-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vruum-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vruum-ai/llms/vruum-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vruum-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/vruum-ai/a2a/vruum-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/vruum-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/vruum-ai/well-known/vruum-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vruum-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/vruum-ai/hosts/vruum-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vruum-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/vruum-ai/vendors/vruum-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vruum-ai-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://vruum.ai/docs/getting-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.vruum.ai</code
- group: auth
  href: https://artifacts.apis.io/vruum-ai/authentication/vruum-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vruum-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vruum-ai/security/vruum-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vruum-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vruum.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://vruum.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://vruum.ai/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://vruum.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://vruum.ai/auth/sign-up?plan=validation&period=month
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vruum.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vruum.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://vruum.ai/faq
created: '2026-11-28'
description: Vruum provides AI‑powered sales and marketing agents that help B2B revenue teams automate outreach, manage pipelines, and close deals. The platform offers a unified engine where marketing, sales, and customer success collaborate, generating drafts for emails, LinkedIn messages, and follow‑ups, and allowing teams to approve or edit AI‑suggested actions before they are sent. Vruum’s solution includes a free 30‑day trial, pricing plans for teams, and integrations that streamline revenue operations across the entire customer journey.
image: https://vruum.ai/opengraph-image?76da29f363e3925e
json_schemas:
- name: BriefingResponse
  property_count: 33
  slug: vruum-ai-briefing-response
- name: ContentWriterRequest
  property_count: 5
  slug: vruum-ai-content-writer-request
- name: FacadeFetchRequest
  property_count: 4
  slug: vruum-ai-facade-fetch-request
- name: FacadeSearchRequest
  property_count: 5
  slug: vruum-ai-facade-search-request
- name: GetRevenueRequest
  property_count: 15
  slug: vruum-ai-get-revenue-request
- name: ManageOutreachRequest
  property_count: 4
  slug: vruum-ai-manage-outreach-request
jsonld:
- class_count: 120
  name: Vruum Ai Context
  property_count: 504
  slug: vruum-ai-context
layout: provider
modified: '2026-11-28'
name: Vruum
nav: Providers
network: true
overview: 'Vruum publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Analytics API, Deals API, Facade API, and 6 more. Tagged areas include Company, Artificial Intelligence, Sales, Marketing, and B2B.


  The Vruum catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vruum''s developer surface includes getting-started guide, authentication, documentation, API reference, pricing, signup flow, support, and 22 more developer resources.'
plans:
- name: Vruum Plans Pricing
  plan_count: 4
  slug: vruum-ai-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Vruum API Rules
  rule_count: 58
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 11
  slug: vruum-ai-rules
score:
  band: developing
  composite: 51.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 50.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.29
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 71.9
    developer_ergonomics: 50.6
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Vruum Authentication
  slug: vruum-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Vruum Domain Security
  slug: vruum-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: vruum-ai-facade-search-fetch
  slug: vruum-ai-facade-search-fetch
  url: https://artifacts.apis.io/vruum-ai/skills/vruum-ai-facade-search-fetch.md
- name: vruum-ai-manage-tasks
  slug: vruum-ai-manage-tasks
  url: https://artifacts.apis.io/vruum-ai/skills/vruum-ai-manage-tasks.md
slug: vruum-ai
tags:
- Company
- Artificial Intelligence
- Sales
- Marketing
- B2B
- Revenue
website: https://vruum.ai/
---
