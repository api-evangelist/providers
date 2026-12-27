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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 20.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://my.vcv.ai
  baseurl_source: declared
  description: The chatbot API from VCV — 2 operation(s) for chatbot.
  name: VCV Chatbot API
  slug: vcv-chatbot-api
- baseURL: https://my.vcv.ai
  baseurl_source: declared
  description: The companies API from VCV — 1 operation(s) for companies.
  name: VCV Companies API
  slug: vcv-companies-api
- baseURL: https://my.vcv.ai
  baseurl_source: declared
  description: The countries API from VCV — 2 operation(s) for countries.
  name: VCV Countries API
  slug: vcv-countries-api
- baseURL: https://my.vcv.ai
  baseurl_source: declared
  description: The enumeration API from VCV — 3 operation(s) for enumeration.
  name: VCV Enumeration API
  slug: vcv-enumeration-api
- baseURL: https://my.vcv.ai
  baseurl_source: declared
  description: The integration API from VCV — 7 operation(s) for integration.
  name: VCV Integration API
  slug: vcv-integration-api
- baseURL: https://my.vcv.ai
  baseurl_source: declared
  description: The interview API from VCV — 3 operation(s) for interview.
  name: VCV Interview API
  slug: vcv-interview-api
- baseURL: https://my.vcv.ai
  baseurl_source: declared
  description: The invite API from VCV — 2 operation(s) for invite.
  name: VCV Invite API
  slug: vcv-invite-api
- baseURL: https://my.vcv.ai
  baseurl_source: declared
  description: The Languages API from VCV — 1 operation(s) for languages.
  name: VCV Languages API
  slug: vcv-languages-api
- baseURL: https://my.vcv.ai
  baseurl_source: declared
  description: The limits API from VCV — 1 operation(s) for limits.
  name: VCV Limits API
  slug: vcv-limits-api
- baseURL: https://my.vcv.ai
  baseurl_source: declared
  description: The response API from VCV — 12 operation(s) for response.
  name: VCV Response API
  slug: vcv-response-api
- baseURL: https://my.vcv.ai
  baseurl_source: declared
  description: The survey API from VCV — 4 operation(s) for survey.
  name: VCV Survey API
  slug: vcv-survey-api
- baseURL: https://my.vcv.ai
  baseurl_source: declared
  description: The tags API from VCV — 4 operation(s) for tags.
  name: VCV Tags API
  slug: vcv-tags-api
- baseURL: https://my.vcv.ai
  baseurl_source: declared
  description: The test API from VCV — 4 operation(s) for test.
  name: VCV Test API
  slug: vcv-test-api
- baseURL: https://my.vcv.ai
  baseurl_source: declared
  description: The users API from VCV — 2 operation(s) for users.
  name: VCV Users API
  slug: vcv-users-api
- baseURL: https://my.vcv.ai
  baseurl_source: declared
  description: The vacancy API from VCV — 23 operation(s) for vacancy.
  name: VCV Vacancy API
  slug: vcv-vacancy-api
- baseURL: https://my.vcv.ai
  baseurl_source: declared
  description: The videointerview API from VCV — 4 operation(s) for videointerview.
  name: VCV Videointerview API
  slug: vcv-videointerview-api
- baseURL: https://my.vcv.ai
  baseurl_source: declared
  description: The webhook API from VCV — 2 operation(s) for webhook.
  name: VCV Webhook API
  slug: vcv-webhook-api
artifact_total: 43
asyncapis:
- description: VCV delivers outbound webhooks for recruitment events. Subscriptions are managed via the Open API v3 company-webhooks endpoints (create/list/get/ update/delete), each carrying a target url, an event t
  name: VCV Webhooks
  slug: vcv-webhooks-asyncapi
collections:
- collection_type: open
  name: VCV chatbot API
  slug: open-vcv-chatbot-api
- collection_type: open
  name: VCV chatbot companies API
  slug: open-vcv-companies-api
- collection_type: open
  name: VCV chatbot countries API
  slug: open-vcv-countries-api
- collection_type: open
  name: VCV chatbot enumeration API
  slug: open-vcv-enumeration-api
- collection_type: open
  name: VCV chatbot integration API
  slug: open-vcv-integration-api
- collection_type: open
  name: VCV chatbot interview API
  slug: open-vcv-interview-api
- collection_type: open
  name: VCV chatbot invite API
  slug: open-vcv-invite-api
- collection_type: open
  name: VCV chatbot Languages API
  slug: open-vcv-languages-api
- collection_type: open
  name: VCV chatbot limits API
  slug: open-vcv-limits-api
- collection_type: open
  name: VCV chatbot response API
  slug: open-vcv-response-api
- collection_type: open
  name: VCV chatbot survey API
  slug: open-vcv-survey-api
- collection_type: open
  name: VCV chatbot tags API
  slug: open-vcv-tags-api
- collection_type: open
  name: VCV chatbot test API
  slug: open-vcv-test-api
- collection_type: open
  name: VCV chatbot users API
  slug: open-vcv-users-api
- collection_type: open
  name: VCV chatbot vacancy API
  slug: open-vcv-vacancy-api
- collection_type: open
  name: VCV chatbot videointerview API
  slug: open-vcv-videointerview-api
- collection_type: open
  name: VCV chatbot webhook API
  slug: open-vcv-webhook-api
common:
- group: commercial
  href: https://artifacts.apis.io/vcv/plans/vcv-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vcv-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/vcv/capabilities/vcv-capability-edges.yml
  title: VCV Business Capability Map
  type: CapabilityMap
  url: capabilities/vcv-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://vcv.ai
- group: docs
  title: ''
  type: Documentation
  url: https://developer.vcv.ru/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.vcv.ru/
- group: commercial
  title: ''
  type: Pricing
  url: https://vcv.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://vcv.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://my.vcv.ai/registration/en
- group: start
  title: ''
  type: Login
  url: https://my.vcv.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vcv.ai/pages/user-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vcv.ai/pages/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://vcv.ai/contact
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/vcvpages
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vcv-ai/
- group: auth
  href: https://artifacts.apis.io/vcv/authentication/vcv-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vcv-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vcv/security/vcv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vcv-domain-security.yml
- group: design
  href: https://artifacts.apis.io/vcv/conventions/vcv-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vcv-conventions.yml
- group: design
  href: https://artifacts.apis.io/vcv/errors/vcv-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vcv-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vcv/lifecycle/vcv-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vcv-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vcv/conformance/vcv-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vcv-conformance.yml
- group: design
  href: https://artifacts.apis.io/vcv/data-model/vcv-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vcv-data-model.yml
- group: docs
  href: https://artifacts.apis.io/vcv/asyncapi/vcv-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/vcv-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/vcv/asyncapi/vcv-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/vcv-webhooks-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/vcv/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/vcv/mcp/vcv-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/vcv-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vcv/llms/vcv-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vcv-llms.txt
- group: other
  href: https://artifacts.apis.io/vcv/overlays/vcv-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vcv-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/vcv/packages/vcv-packages.yml
  title: ''
  type: Packages
  url: packages/vcv-packages.yml
- group: other
  href: https://artifacts.apis.io/vcv/privacy/vcv-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vcv-privacy-policy.yml
created: '2026-07-17'
description: VCV is a recruitment-automation platform offering video interviews, candidate screening, assessments, and chatbot pre-screening for high-volume, graduate, and professional hiring, used by enterprises like PwC, PepsiCo, and Danone. Its VCV Open API v3 is a bearer-token REST API covering vacancies, candidate responses, video interviews, tests, surveys, invites, tags, users, and company webhooks, documented via Swagger UI at developer.vcv.ru.
finops:
- has_sources: true
  method: derived
  name: VCV Finops
  primary_unit: subscription
  service_category: ''
  slug: vcv-finops
  template: false
image: https://static.tildacdn.net/tild3164-3465-4133-a335-363938393334/vcv_badge.png
layout: provider
modified: '2026-07-21'
name: VCV
nav: Providers
network: true
overview: 'VCV publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Chatbot API, Companies API, Countries API, and 14 more. Tagged areas include Company, Recruiting, Human Resources, Video Interviews, and Talent Acquisition.


  The VCV catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  VCV''s developer surface includes documentation, API reference, pricing, engineering blog, signup flow, support, authentication, and 22 more developer resources.'
plans:
- name: VCV Plans Pricing
  plan_count: 10
  slug: vcv-plans-pricing
- name: VCV Price Estimates
  plan_count: 0
  slug: vcv-price-estimates
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: VCV API Rules
  rule_count: 57
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 10
  slug: vcv-rules
score:
  band: developing
  composite: 43.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 18.8
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.95
  coverage:
    artifact_dirs: 31
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 57.0
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 43.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vcv/vcv-2026-09-02T165534.png
security:
- kind: authentication
  name: VCV Authentication
  slug: vcv-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: VCV Domain Security
  slug: vcv-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Subscribe to VCV recruitment events via webhooks
  slug: vcv-manage-webhook-subscriptions
  url: https://artifacts.apis.io/vcv/skills/vcv-manage-webhook-subscriptions.md
- name: Screen candidate responses and advance them through the funnel
  slug: vcv-screen-and-advance-candidates
  url: https://artifacts.apis.io/vcv/skills/vcv-screen-and-advance-candidates.md
slug: vcv
tags:
- Company
- Recruiting
- Human Resources
- Video Interviews
- Talent Acquisition
- Hiring
- Assessment
website: https://vcv.ai
---
