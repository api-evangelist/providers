---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://modernfertility.com'', ''status'': 301, ''note'': ''declared website redirects to https://ro.co/fertility/ — a different registrable domain (modernfertility.com -> ro.co), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://modernfertility.com
- group: company
  title: ''
  type: Blog
  url: https://ro.co/blog/articles/
- group: operate
  title: ''
  type: Support
  url: https://ro.co/faq/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ro.co/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ro.co/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/modern-fertility/security/modern-fertility-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modern-fertility-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/modern-fertility/well-known/modern-fertility-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/modern-fertility-security.txt
- group: agent
  href: https://artifacts.apis.io/modern-fertility/well-known/modern-fertility-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/modern-fertility-well-known.yml
- group: auth
  href: https://artifacts.apis.io/modern-fertility/security/modern-fertility-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/modern-fertility-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/ro
- group: commercial
  href: https://artifacts.apis.io/modern-fertility/terms/modern-fertility-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/modern-fertility-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/modern-fertility/privacy/modern-fertility-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/modern-fertility-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/modern-fertility/eligibility/modern-fertility-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/modern-fertility-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/modern-fertility/ai-preferences/modern-fertility-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/modern-fertility-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/modern-fertility/data-license/modern-fertility-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/modern-fertility-data-license.yml
created: '2026-07-17'
description: 'Modern Fertility is a women''s health company offering at-home fertility and hormone testing along with pregnancy, ovulation and prenatal products. Its flagship Modern Fertility Hormone Test lets people measure reproductive hormones from home and review results with providers. The company was acquired by telehealth provider Ro and is now operated as part of Ro: modernfertility.com redirects to ro.co/fertility and the brand''s products, accounts, legal terms and security program are served under the parent Ro platform. Modern Fertility exposes no public developer or API surface; this profile tracks it as a consumer health brand within the API Evangelist network.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/modern-fertility.png
layout: provider
modified: '2026-07-20'
name: Modern Fertility
nav: Providers
network: true
overview: 'Modern Fertility is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Fertility, Women''s Health, and Hormone Testing.


  Modern Fertility''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.69
      facet: regulatory
      mean: 12.1
      score: 16.7
      weight: 0.15
    base: 13.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.53
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 14.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Modern Fertility Domain Security
  slug: modern-fertility-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Modern Fertility Vulnerability Disclosure
  slug: modern-fertility-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: modern-fertility
tags:
- Company
- Health
- Fertility
- Women's Health
- Hormone Testing
- Diagnostics
- Telehealth
- Consumer Health
website: https://modernfertility.com
---
