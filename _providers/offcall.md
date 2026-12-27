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
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.offcall.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.offcall.com/sign-up
- group: operate
  title: ''
  type: Support
  url: mailto:contact@offcall.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.offcall.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.offcall.com/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/offcall/security/offcall-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/offcall-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/offcall/llms/offcall-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/offcall-llms.txt
- group: commercial
  href: https://artifacts.apis.io/offcall/terms/offcall-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/offcall-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/offcall/privacy/offcall-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/offcall-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/offcall/eligibility/offcall-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/offcall-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/offcall/ai-preferences/offcall-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/offcall-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/offcall/data-license/offcall-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/offcall-data-license.yml
created: '2026-07-17'
description: Offcall is a career and practice platform for physicians, backed by Bloomberg Beta. It provides confidential, anonymous physician salary and compensation benchmarking, and a verified clinician-to-clinician patient referrals network with HIPAA-compliant messaging for care coordination, delivered through web and mobile (iOS and Android) applications. Offcall does not currently publish a public developer API, developer portal, or OpenAPI specification; this profile was surfaced through the Bloomberg Beta portfolio and enriched with the identity and domain-security signals that are publicly available.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/offcall.png
layout: provider
modified: '2026-07-20'
name: Offcall
nav: Providers
network: true
overview: 'Offcall is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Physicians, Compensation, and Referrals.


  Offcall''s developer surface includes signup flow, support, and 10 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 15.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.36
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/offcall/offcall-2026-08-07T190017.png
security:
- kind: domain-security
  name: Offcall Domain Security
  slug: offcall-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: offcall
tags:
- Company
- Healthcare
- Physicians
- Compensation
- Referrals
- Clinical
- HIPAA
website: https://www.offcall.com/
---
