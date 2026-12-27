---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
  href: https://artifacts.apis.io/camber/plans/camber-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/camber-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/camber/rate-limits/camber-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/camber-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.camber.health
- group: company
  title: ''
  type: About
  url: https://www.camber.health/company
- group: start
  title: ''
  type: SignUp
  url: https://app.camber.health/login
- group: start
  title: ''
  type: Login
  url: https://app.camber.health/login
- group: company
  title: ''
  type: Blog
  url: https://www.camber.health/company/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.camber.health/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.camber.health/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.camber.health/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/camber/security/camber-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/camber-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/camber/security/camber-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/camber-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/camberhealth/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Juniper-Health
- group: auth
  title: ''
  type: Compliance
  url: https://www.camber.health/platform
- group: design
  href: https://artifacts.apis.io/camber/conformance/camber-conformance.yml
  title: ''
  type: Conformance
  url: conformance/camber-conformance.yml
- group: agent
  href: https://artifacts.apis.io/camber/llms/camber-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/camber-llms.txt
- group: commercial
  href: https://artifacts.apis.io/camber/terms/camber-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/camber-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/camber/privacy/camber-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/camber-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/camber/eligibility/camber-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/camber-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/camber/ai-preferences/camber-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/camber-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/camber/data-license/camber-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/camber-data-license.yml
coverage:
  checked: '2026-08-15'
  detail: 'Camber runs a real production API at api.camber.health (AWS API Gateway behind Cloudflare) that answers HTTP 401 with `WWW-Authenticate: Bearer` on every single path — including /openapi.json and every /.well-known/* path — and it publishes no developer portal, reference or docs host at all (docs.camber.health and developer.camber.health do not resolve), so the contract is readable only by an authenticated customer.'
  evidence:
  - status: 401
    url: https://api.camber.health/openapi.json
  - status: 401
    url: https://api.camber.health/
  - status: 404
    url: https://www.camber.health/developers
  - status: 404
    url: https://www.camber.health/llms.txt
  reason: customer-only-docs
  state: gated
created: '2026-07-17'
description: Camber is a healthcare revenue cycle management (RCM) and medical billing software platform purpose-built for specialty care providers, including ABA (applied behavior analysis) therapy, physical therapy, and ENT and allergy clinics. The platform automates the full claims lifecycle — creation and submission, pre-submission scrubbing and eligibility verification, payment posting and reconciliation, and denial management and prevention — using a rules engine and AI trained on billions of dollars in real claims data, combined with human review where judgment matters. Founded in 2021 (Y Combinator W21, rebranded from Juniper Behavioral Health to Camber), the New York-based company is backed by Craft Ventures, a16z, and Y Combinator, and processes over a million claims annually for hundreds of specialty care providers across all 50 states.
image: https://rwqqrnsxhishecvdnalx.supabase.co/storage/v1/object/public/assets/8c14c2ae-b41e-4c31-8afb-9c947abb4801/02740e5b-c5e3-4202-8bfc-6fdab7588fc5.png
layout: provider
modified: '2026-08-15'
name: Camber
nav: Providers
network: true
overview: 'Camber is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Revenue Cycle Management, and Medical Billing.


  Camber''s developer surface includes signup flow, engineering blog, and 20 more developer resources.'
plans:
- name: Camber Plans Pricing
  plan_count: 0
  slug: camber-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Camber Rate Limits
  slug: camber-rate-limits
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 12.1
      score: 25.1
      weight: 0.15
    base: 16.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.93
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/camber/camber-2026-07-25T204252.png
security:
- kind: domain-security
  name: Camber Domain Security
  slug: camber-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Camber Vulnerability Disclosure
  slug: camber-vulnerability-disclosure
  summary_line: Hackerone · contact published
slug: camber
tags:
- Company
- Health
- Healthcare
- Revenue Cycle Management
- Medical Billing
- Claims
- Behavioral Health
- Health Tech
website: https://www.camber.health
---
