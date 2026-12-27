---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/rilla/plans/rilla-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rilla-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rilla/rate-limits/rilla-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rilla-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/rilla/security/rilla-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rilla-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rilla/security/rilla-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rilla-domain-security.yml
- group: auth
  title: ''
  type: Security
  url: https://app.rilla.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/rilla/well-known/rilla-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rilla-security.txt
- group: agent
  href: https://artifacts.apis.io/rilla/well-known/rilla-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rilla-well-known.yml
- group: agent
  href: https://artifacts.apis.io/rilla/llms/rilla-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rilla-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.rilla.com
- group: start
  title: ''
  type: Login
  url: https://app.rilla.com/
- group: company
  title: ''
  type: Blog
  url: https://www.rilla.com/learn/rilla-labs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rillavoice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rilla.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rilla.com/terms-and-conditions
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.rilla.com/changelog
- group: commercial
  href: https://artifacts.apis.io/rilla/terms/rilla-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rilla-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rilla/privacy/rilla-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rilla-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rilla/eligibility/rilla-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rilla-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rilla/ai-preferences/rilla-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rilla-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rilla/data-license/rilla-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rilla-data-license.yml
coverage:
  checked: '2026-08-14'
  detail: Rilla's production API is the private backend of its own apps — every path under https://api.rillavoice.com/api/v1/ returns HTTP 401 "Invalid Token" and requires an active tenant session — and Rilla publishes no developer portal, reference or spec anywhere on rilla.com to read instead.
  evidence:
  - status: 401
    url: https://api.rillavoice.com/api/v1/
  - status: 401
    url: https://api.rillavoice.com/api/v1/openapi.json
  - status: 403
    url: https://api.apirilla.com/openapi.json
  - status: 404
    url: https://www.rilla.com/llms.txt
  - status: 200
    url: https://app.rilla.com/.well-known/security.txt
  reason: customer-only-docs
  state: gated
created: '2026-07-17'
description: Rilla is an AI conversation-intelligence and coaching platform built for in-person and outside sales teams. Reps record their face-to-face customer conversations, and Rilla transcribes and analyzes them so managers can run virtual "ridealongs" and deliver targeted, data-driven coaching at scale. The platform surfaces talk patterns, objection handling, and outcome analytics across thousands of field conversations to help teams raise close rates, increase ticket size, and speed up rep ramp. Rilla is a GV (Google Ventures) portfolio company in the AI sector. Rilla runs a real production API — api.rillavoice.com/api/v1/, the private backend of its web and mobile apps, which answers every path with 401 Invalid Token — plus an AWS API Gateway webhook receiver its partner SPOTIO documents, but it publishes no developer portal, reference, SDK, or machine-readable specification of any kind, and its CRM integrations are delivered by consuming the Merge unified API rather than by exposing
  a contract. This record captures its public web identity, the RFC 9116 security.txt it serves from app.rilla.com, and live domain-security and well-known probes.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rilla.png
layout: provider
modified: '2026-08-14'
name: Rilla
nav: Providers
network: true
overview: 'Rilla is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Conversation Intelligence, Sales, and Coaching.


  Rilla''s developer surface includes engineering blog, changelog, and 18 more developer resources.'
plans:
- name: Rilla Plans Pricing
  plan_count: 0
  slug: rilla-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Rilla Rate Limits
  slug: rilla-rate-limits
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 18.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.46
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 19.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rilla/rilla-2026-09-02T153836.png
security:
- kind: domain-security
  name: Rilla Domain Security
  slug: rilla-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rilla Vulnerability Disclosure
  slug: rilla-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: rilla
tags:
- Company
- Artificial Intelligence
- Conversation Intelligence
- Sales
- Coaching
- Sales Enablement
- Speech Analytics
- Machine Learning
website: https://www.rilla.com
---
