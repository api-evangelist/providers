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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/verbal/plans/verbal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/verbal-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/verbal/rate-limits/verbal-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/verbal-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://tryverbal.com
- group: company
  title: ''
  type: Blog
  url: https://tryverbal.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.tryverbal.com
- group: start
  title: ''
  type: SignUp
  url: https://tryverbal.com/demo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tryverbal.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tryverbal.com/terms-and-conditions
- group: auth
  href: https://artifacts.apis.io/verbal/security/verbal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verbal-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Salusive
- group: auth
  title: ''
  type: Compliance
  url: https://www.tryverbal.com/features/secure-hipaa-compliant
- group: design
  href: https://artifacts.apis.io/verbal/conformance/verbal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/verbal-conformance.yml
- group: agent
  href: https://artifacts.apis.io/verbal/llms/verbal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verbal-llms.txt
- group: other
  href: https://artifacts.apis.io/verbal/compliance/verbal-compliance.yml
  title: ''
  type: Attestations
  url: compliance/verbal-compliance.yml
coverage:
  checked: '2026-08-14'
  detail: Verbal ships only an end-user SaaS app and a Chrome extension; the "simple API connection" language on its integrations pages is Verbal calling RingCentral, NICE and Healthie, and its own app backend (svc-amd.app.tryverbal.com, FastAPI) has /docs, /redoc and /openapi.json all disabled behind a CORS allow-list pinned to app.tryverbal.com.
  evidence:
  - status: 404
    url: https://www.tryverbal.com/developers
  - status: 404
    url: https://www.tryverbal.com/docs
  - status: 404
    url: https://svc-amd.app.tryverbal.com/openapi.json
  - status: 200
    url: https://svc-amd.app.tryverbal.com/health
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Verbal (tryverbal.com), from Salusive Health, is an AI-powered clinical compliance and quality-assurance platform for healthcare organizations. It automatically audits patient interactions — phone and video calls, telehealth visits, AI-agent conversations, and clinical chart notes — against customizable regulatory and quality checklists, scoring compliance in real time and surfacing gaps for supervisors and QA teams. Verbal connects to communications and EHR platforms including RingCentral, NICE, Zoom, Five9, Healthie, Epic, and Athena, and ships a Chrome extension for clinicians. It publishes a healthcare compliance posture — HIPAA compliant, HITRUST certified, CPRA, BAAs with all customers, PII redaction and US data residency. As of this enrichment pass the company exposes no public developer API — the API language on its site describes Verbal consuming partner platform APIs, not an API it publishes, and there is no developer portal, reference, machine-readable spec, or SDK
  on any Verbal host. Backed by 500 Global.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/verbal.png
layout: provider
modified: '2026-07-21'
name: Verbal
nav: Providers
network: true
overview: 'Verbal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Compliance, Artificial Intelligence, and Quality Assurance.


  Verbal''s developer surface includes engineering blog, signup flow, and 12 more developer resources.'
plans:
- name: Verbal Plans Pricing
  plan_count: 0
  slug: verbal-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Verbal Rate Limits
  slug: verbal-rate-limits
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 12.1
      score: 15.2
      weight: 0.15
    base: 16.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.93
  coverage:
    artifact_dirs: 13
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
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 16.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: cpra
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/verbal/verbal-2026-10-11T193258.png
security:
- kind: domain-security
  name: Verbal Domain Security
  slug: verbal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: verbal
tags:
- Company
- Healthcare
- Compliance
- Artificial Intelligence
- Quality Assurance
- Clinical Documentation
- Conversation Intelligence
website: https://tryverbal.com
---
