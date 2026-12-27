---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/careercorner-ai/well-known/careercorner-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/careercorner-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/careercorner-ai/hosts/careercorner-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/careercorner-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/careercorner-ai/vendors/careercorner-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/careercorner-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/careercorner-ai/security/careercorner-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/careercorner-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://careercorner.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://careercorner.ai/about
- group: commercial
  title: ''
  type: Pricing
  url: https://careercorner.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://careercorner.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://careercorner.ai/privacy
- group: auth
  title: ''
  type: Security
  url: https://careercorner.ai/security
- group: commercial
  href: https://artifacts.apis.io/careercorner-ai/terms/careercorner-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/careercorner-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/careercorner-ai/privacy/careercorner-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/careercorner-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/careercorner-ai/eligibility/careercorner-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/careercorner-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/careercorner-ai/ai-preferences/careercorner-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/careercorner-ai-ai-preferences.yml
coverage:
  checked: '2026-11-03'
  detail: No public API documentation or machine‑readable contract was found on the provider's domain.
  evidence:
  - status: 404
    url: https://api.careercorner.ai/openapi.json
  - status: 200
    url: https://careercorner.ai/.well-known/oauth-protected-resource
  reason: no-developer-program
  state: none
created: '2026-11-03'
description: CareerCorner provides an AI‑powered job search coaching platform that helps users define career goals, receive personalized job‑matching strategies, and track applications. The service scans millions of open positions daily, offers resume tailoring, interview preparation, and real‑time market insights, all within an open‑alpha web app. It emphasizes user control, transparency of AI reasoning, and does not submit applications on behalf of users.
image: https://careercorner.ai/og.png
layout: provider
modified: '2026-11-03'
name: CareerCorner
nav: Providers
network: true
overview: 'CareerCorner is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Job Search, Coaching, Careers, and Platform.


  CareerCorner''s developer surface includes documentation, pricing, and 12 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 14.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.06
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 14.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CareerCorner Domain Security
  slug: careercorner-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: careercorner-ai
tags:
- Artificial Intelligence
- Job Search
- Coaching
- Careers
- Platform
- Company
website: https://careercorner.ai/
---
