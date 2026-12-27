---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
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
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://praxispro.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.praxispro.ai/blog
- group: operate
  href: https://artifacts.apis.io/praxispro-ai/changelog/praxispro-ai-changelog.yml
  title: Release Notes
  type: ChangeLog
  url: changelog/praxispro-ai-changelog.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.praxispro.ai/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.praxispro.ai/security
- group: auth
  href: https://artifacts.apis.io/praxispro-ai/security/praxispro-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/praxispro-ai-vulnerability-disclosure.yml
- group: auth
  title: SOC 2 Type II
  type: Compliance
  url: https://www.praxispro.ai/security
- group: auth
  href: https://artifacts.apis.io/praxispro-ai/security/praxispro-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/praxispro-ai-domain-security.yml
- group: design
  href: https://artifacts.apis.io/praxispro-ai/conformance/praxispro-ai-conformance.yml
  title: Standards and compliance conformance
  type: Conformance
  url: conformance/praxispro-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/praxispro-ai/lifecycle/praxispro-ai-lifecycle.yml
  title: Versioning, deprecation and status posture
  type: Lifecycle
  url: lifecycle/praxispro-ai-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/praxispro-ai/plans/praxispro-ai-plans-pricing.yml
  title: Pricing and packaging (none published)
  type: Plans
  url: plans/praxispro-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/praxispro-ai/rate-limits/praxispro-ai-rate-limits.yml
  title: Rate limits (none published)
  type: RateLimits
  url: rate-limits/praxispro-ai-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/praxispro-ai/llms/praxispro-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/praxispro-ai-llms.txt
- group: operate
  title: Contact
  type: Support
  url: https://www.praxispro.ai/contact-us
- group: start
  title: Customer sign-in
  type: Login
  url: https://app.praxispro.ai/login
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/praxispro-ai/
- group: other
  href: https://artifacts.apis.io/praxispro-ai/privacy/praxispro-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/praxispro-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/praxispro-ai/compliance/praxispro-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/praxispro-ai-compliance.yml
coverage:
  checked: '2026-08-14'
  detail: PraxisPro ships an enterprise life-sciences training SaaS with no developer program at all — its own 20-URL sitemap has no docs, pricing or developer page, and the one host named api.praxispro.ai is a CNAME to the third-party vendor api.rev.ai rather than a PraxisPro API.
  evidence:
  - status: 200
    url: https://www.praxispro.ai/sitemap.xml
  - status: 404
    url: https://www.praxispro.ai/docs
  - status: 404
    url: https://app.praxispro.ai/openapi.json
  - status: 404
    url: https://api.praxispro.ai/openapi.json
  - status: 403
    url: https://tm4ggh1m3b.execute-api.us-east-1.amazonaws.com/
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: PraxisPro AI is an AI-powered training platform built to modernize pharmaceutical and medical device sales training for life sciences organizations. Its modules include PraxisPlay (AI roleplay simulations with realistic healthcare-provider agents), PraxisCertify (certification tracking and knowledge-gap identification), PraxisCoach (performance coaching and feedback), and PraxisIntelligence (analytics and insights for management). The platform serves sales reps, trainers, managers, MSLs, compliance, and marketing teams with personalized, AI-driven scenarios, immediate feedback, and performance tracking. Backed by Techstars. Delivered as a SaaS product; no public developer API surface is published at the time of enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/praxispro-ai.png
layout: provider
modified: '2026-08-14'
name: PraxisPro AI
nav: Providers
network: true
overview: 'PraxisPro AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Sales Training, Sales Enablement, and Life Sciences.


  PraxisPro AI''s developer surface includes engineering blog, changelog, support, and 15 more developer resources.'
plans:
- name: PraxisPro AI Plans Pricing
  plan_count: 0
  slug: praxispro-ai-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: PraxisPro AI Rate Limits
  slug: praxispro-ai-rate-limits
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 12.1
      score: 20.8
      weight: 0.15
    base: 18.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.6
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 23.8
  previous_composite: 19.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/praxispro-ai/praxispro-ai-2026-09-02T151904.png
security:
- kind: domain-security
  name: PraxisPro AI Domain Security
  slug: praxispro-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PraxisPro AI Vulnerability Disclosure
  slug: praxispro-ai-vulnerability-disclosure
  summary_line: contact published
slug: praxispro-ai
tags:
- Company
- Artificial Intelligence
- Sales Training
- Sales Enablement
- Life Sciences
- Pharmaceuticals
- Medical Devices
- Role-Play Simulation
- Learning and Development
website: https://praxispro.ai/
---
