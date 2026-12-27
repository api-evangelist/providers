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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://strongkeep.com/feed.xml
- group: company
  title: ''
  type: Website
  url: https://strongkeep.com
- group: commercial
  title: ''
  type: Pricing
  url: https://strongkeep.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.strongkeep.com/register
- group: start
  title: ''
  type: Login
  url: https://app.strongkeep.com/login
- group: operate
  title: ''
  type: Support
  url: https://help.strongkeep.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.strongkeep.com
- group: company
  title: ''
  type: Blog
  url: https://strongkeep.com/news-updates/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://strongkeep.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.strongkeep.com/privacy-policy/
- group: auth
  title: ''
  type: SecurityTxt
  url: https://www.strongkeep.com/.well-known/security.txt
- group: agent
  href: https://artifacts.apis.io/strongkeep/well-known/strongkeep-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/strongkeep-well-known.yml
- group: auth
  href: https://artifacts.apis.io/strongkeep/security/strongkeep-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/strongkeep-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.strongkeep.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/strongkeep/security/strongkeep-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/strongkeep-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/strongkeep/llms/strongkeep-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/strongkeep-llms.txt
- group: commercial
  href: https://artifacts.apis.io/strongkeep/terms/strongkeep-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/strongkeep-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/strongkeep/privacy/strongkeep-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/strongkeep-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/strongkeep/eligibility/strongkeep-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/strongkeep-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/strongkeep/ai-preferences/strongkeep-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/strongkeep-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/strongkeep/data-license/strongkeep-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/strongkeep-data-license.yml
created: '2026-07-17'
description: StrongKeep is a cybersecurity platform built for small and medium-sized businesses (SMBs) that lack a dedicated IT team or a large security budget. It bundles malware protection, scam and phishing protection, security-awareness ("secure habits") training, human-risk monitoring, and compliance readiness (such as Cyber Essentials) into a single dashboard, with most customers reportedly going live within 60 minutes. StrongKeep offers a free no-install security scan, plans starting at $39/month, and vertical solutions for healthcare clinics and professional-services firms. It is a portfolio company of 500 Global. StrongKeep does not currently publish a public API, developer portal, or SDKs; this profile was enriched by the API Evangelist pipeline from its public web surface (identity, security.txt, and domain-security probes).
image: https://www.strongkeep.com/assets/images/landing_page_bg.avif
layout: provider
modified: '2026-10-06'
name: Strongkeep
nav: Providers
network: true
overview: 'Strongkeep is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Security, Small Business, and Malware Protection.


  Strongkeep''s developer surface includes pricing, signup flow, support, engineering blog, and 17 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 19.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.65
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 20.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/strongkeep/strongkeep-2026-09-02T161034.png
security:
- kind: domain-security
  name: Strongkeep Domain Security
  slug: strongkeep-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Strongkeep Vulnerability Disclosure
  slug: strongkeep-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: strongkeep
tags:
- Company
- Cybersecurity
- Security
- Small Business
- Malware Protection
- Phishing
- Security Awareness Training
- Compliance
- Human Risk
- 500 Global
website: https://strongkeep.com
---
