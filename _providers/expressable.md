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
- group: auth
  href: https://artifacts.apis.io/expressable/security/expressable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/expressable-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.expressable.com/
- group: company
  title: ''
  type: About
  url: https://www.expressable.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://www.expressable.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.expressable.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.expressable.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.expressable.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.expressable.com/learning-center
- group: agent
  href: https://artifacts.apis.io/expressable/llms/expressable-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/expressable-llms.txt
- group: commercial
  title: ''
  type: NoticeOfPrivacyPractices
  url: https://www.expressable.com/notice-of-privacy-practices
- group: other
  title: ''
  type: Accessibility
  url: https://www.expressable.com/accessibility-statement
- group: commercial
  href: https://artifacts.apis.io/expressable/plans/expressable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/expressable-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/expressable/rate-limits/expressable-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/expressable-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/expressable/conformance/expressable-conformance.yml
  title: ''
  type: Conformance
  url: conformance/expressable-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.expressable.com/notice-of-privacy-practices
- group: commercial
  href: https://artifacts.apis.io/expressable/terms/expressable-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/expressable-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/expressable/privacy/expressable-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/expressable-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/expressable/compliance/expressable-compliance.yml
  title: ''
  type: Attestations
  url: compliance/expressable-compliance.yml
- group: other
  href: https://artifacts.apis.io/expressable/eligibility/expressable-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/expressable-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/expressable/ai-preferences/expressable-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/expressable-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/expressable/data-license/expressable-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/expressable-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: Expressable is a direct-to-consumer telehealth speech-therapy practice whose only software surface is a patient client portal at app.expressable.com — a Cloudflare Pages SPA whose bundle calls Stripe, Mixpanel and LaunchDarkly but no first-party API host; there is no api., docs. or developer. subdomain in DNS and every spec path on www.expressable.com 404s.
  evidence:
  - status: 404
    url: https://www.expressable.com/openapi.json
  - status: 404
    url: https://www.expressable.com/graphql
  - status: 404
    url: https://www.expressable.com/.well-known/agent-card.json
  - status: 200
    url: https://www.expressable.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-08-12'
description: 'Expressable is an online speech therapy platform based in Austin, Texas that connects children and adults with licensed speech-language pathologists for one-on-one virtual teletherapy sessions across the United States. Founded by speech-language pathologist Leanne Sherred, the company treats speech delays, stuttering, apraxia, aphasia, dysarthria, autism-related communication challenges, voice and swallowing disorders, accent modification and gender-affirming voice training through a client portal at app.expressable.com, and works with both insurance plans and private pay. Expressable is a direct-to-consumer and payer-facing healthcare services company: it publishes an llms.txt for AI agents but no public developer program, API reference, or machine-readable API contract.'
image: https://images.ctfassets.net/w45yni3hcp6l/66LZvHEALOCDaE9QComTUt/60f5f517a8b398af7262138c30e9ff93/home-preview-image.png
layout: provider
modified: '2026-08-12'
name: Expressable
nav: Providers
network: true
overview: 'Expressable is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Telehealth, and Speech Therapy.


  Expressable''s developer surface includes pricing, engineering blog, and 19 more developer resources.'
plans:
- name: Expressable Plans Pricing
  plan_count: 0
  slug: expressable-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Expressable Rate Limits
  slug: expressable-rate-limits
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 12.1
      score: 14.3
      weight: 0.15
    base: 20.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.85
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 20.9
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/expressable/expressable-2026-09-02T145451.png
security:
- kind: domain-security
  name: Expressable Domain Security
  slug: expressable-domain-security
  summary_line: TLSv1.3 · HSTS
slug: expressable
tags:
- Company
- Health
- Healthcare
- Telehealth
- Speech Therapy
- Teletherapy
- Digital Health
- Consumer Health
- Behavioral Health
website: https://www.expressable.com/
---
