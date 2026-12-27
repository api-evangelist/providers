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
    agent_skills: false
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
    mcp_registry_listing: na
    mcp_server: false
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Authenticated Apollo GraphQL API backing the Viso Now agentic computer vision app. Anonymous access is denied (HTTP 403); sign-in is via Google Identity Services with a session credential. GraphQL int
  name: Viso Now GraphQL API
  slug: viso-now-graphql-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/viso/plans/viso-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/viso-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://viso.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.now.viso.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.now.viso.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://viso.ai/viso-now/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://now.viso.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://viso.ai/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://viso.ai/legal/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.viso.ai/status/viso-now
- group: auth
  href: https://artifacts.apis.io/viso/authentication/viso-authentication.yml
  title: ''
  type: Authentication
  url: authentication/viso-authentication.yml
- group: design
  href: https://artifacts.apis.io/viso/lifecycle/viso-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/viso-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/viso/conformance/viso-conformance.yml
  title: ''
  type: Conformance
  url: conformance/viso-conformance.yml
- group: agent
  href: https://artifacts.apis.io/viso/well-known/viso-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/viso-well-known.yml
- group: agent
  href: https://artifacts.apis.io/viso/llms/viso-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/viso-llms.txt
- group: auth
  href: https://artifacts.apis.io/viso/security/viso-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viso-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/viso/terms/viso-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/viso-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/viso/privacy/viso-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/viso-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/viso/eligibility/viso-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/viso-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/viso/data-license/viso-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/viso-data-license.yml
created: '2026-07-17'
description: 'viso.ai builds Visual General Intelligence, a new kind of computer vision that understands any scene out of the box without data collection, annotation, or per-question retraining. The company ships two products: Viso Suite, an industry- and hardware-agnostic no-code/low-code cloud platform to build, deploy, scale, and operate real-world computer vision applications; and Viso Now, an agentic computer vision platform whose vision agents connect a camera feed, recognize the scene, write the detection logic, and wire the alerts on auto-pilot. Viso Now plugs into the cameras and video systems teams already run through ready-made connectors, then pushes outputs anywhere: alerts to Slack, Teams, or email, and media forwarded into any ERP, BI tool, or third-party system over a direct API. The Viso Now backend is exposed as an authenticated Apollo GraphQL API at now.viso.ai with Google sign-in.'
image: https://viso.ai/wp-content/uploads/2021/03/viso-ai-logo.png
layout: provider
modified: '2026-07-21'
name: VISO
nav: Providers
network: true
overview: 'VISO is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Computer Vision, Machine Learning, and Video Analytics.


  VISO''s developer surface includes documentation, pricing, signup flow, authentication, and 15 more developer resources.'
plans:
- name: VISO Plans Pricing
  plan_count: 4
  slug: viso-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 21.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.43
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 21.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/viso/viso-2026-09-02T170044.png
security:
- kind: authentication
  name: VISO Authentication
  slug: viso-authentication
  summary_line: oauth2/session · 2 schemes
- kind: domain-security
  name: VISO Domain Security
  slug: viso-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: viso
tags:
- Company
- Artificial Intelligence
- Computer Vision
- Machine Learning
- Video Analytics
- Vision Agents
- Edge AI
- GraphQL
- No-Code
website: https://viso.ai/
---
