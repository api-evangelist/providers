---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/ora-ai/plans/ora-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ora-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ora-ai/conformance/ora-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ora-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ora-ai/llms/ora-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ora-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/ora-ai/hosts/ora-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ora-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/ora-ai/integrations/ora-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ora-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ora-ai/vendors/ora-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ora-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ora-ai/security/ora-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ora-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ora-ai/security/ora-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ora-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.oraai.com/
- group: company
  title: ''
  type: Blog
  url: https://www.oraai.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oraai.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oraai.com/terms
- group: operate
  title: ''
  type: HelpCenter
  url: https://app.oraai.com/help
- group: start
  title: ''
  type: Login
  url: https://app.oraai.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://app.oraai.com/pricing
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.oraai.com/privacy
coverage:
  checked: '2026-12-23'
  detail: 'Ora AI is a consumer and institutional study app with no developer program: oraai.com has no docs or API reference (/docs 404), api.oraai.com is an undocumented private backend whose root returns {"message":"Hello World."} and whose /openapi.json, /swagger.json and /graphql return Fastify 404s, and the only machine-readable surfaces are its llms.txt context files.'
  evidence:
  - status: 404
    url: https://www.oraai.com/docs
  - status: 200
    url: https://api.oraai.com/
  - status: 404
    url: https://api.oraai.com/openapi.json
  - status: 200
    url: https://www.oraai.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Ora AI is an AI-powered study platform for medical and nursing students, operated by Synaptiq Learning Inc. (founded 2022, Y Combinator and General Catalyst backed). It combines a spaced-repetition question bank, flashcards, videos, a medical library and an AI tutor into an adaptive daily study plan for preclinical courses, USMLE Step 1-3, COMLEX, NBME shelf exams and the NCLEX, on web, iOS and Android, and licenses to medical and nursing programs with LTI 1.3 Advantage LMS integration and a live faculty view of cohort performance. Ora publishes no public developer API.
image: https://ora-imgs.s3.us-west-1.amazonaws.com/ogimg.jpg
layout: provider
modified: '2026-12-23'
name: Ora AI
nav: Providers
network: true
overview: 'Ora AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Medical Education, Exam Preparation, and Artificial Intelligence.


  Ora AI''s developer surface includes engineering blog, pricing, and 14 more developer resources.'
plans:
- name: Ora AI Plans Pricing
  plan_count: 3
  slug: ora-ai-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 12.1
      score: 17.2
      weight: 0.15
    base: 20.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.33
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ora AI Domain Security
  slug: ora-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Ora AI Trust Center
  slug: ora-ai-trust-center
  summary_line: trust center published
slug: ora-ai
tags:
- Company
- Education
- Medical Education
- Exam Preparation
- Artificial Intelligence
- Healthcare
- LMS
website: https://www.oraai.com/
---
