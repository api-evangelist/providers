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
artifact_total: 2
common:
- group: operate
  title: ''
  type: Support
  url: https://www.pindrop.com/company/customer-support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pindrop.com/privacy/
- group: auth
  href: https://artifacts.apis.io/pindrop-security/security/pindrop-security-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pindrop-security-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pindrop-security/security/pindrop-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pindrop-security-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pindrop.com/
- group: company
  title: ''
  type: About
  url: https://www.pindrop.com/company/
- group: company
  title: ''
  type: Blog
  url: https://www.pindrop.com/research/
- group: commercial
  title: ''
  type: Privacy
  url: https://www.pindrop.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pindrop.com/pindrop-security-website-terms-of-use/
- group: start
  title: ''
  type: SignUp
  url: https://www.pindrop.com/request-a-demo/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pindrop
- group: auth
  title: ''
  type: Compliance
  url: https://trust.pindrop.com/
- group: commercial
  href: https://artifacts.apis.io/pindrop-security/terms/pindrop-security-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pindrop-security-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pindrop-security/privacy/pindrop-security-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pindrop-security-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pindrop-security/eligibility/pindrop-security-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pindrop-security-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pindrop-security/ai-preferences/pindrop-security-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pindrop-security-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pindrop-security/data-license/pindrop-security-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pindrop-security-data-license.yml
created: '2026-07-17'
description: Pindrop is an Atlanta-based voice security and identity company founded in 2011 by Georgia Tech researchers. Its "Real Human + Right Human" platform detects deepfakes, prevents fraud, and authenticates callers across voice, video, and digital channels for contact centers and virtual meetings. Core products are Pindrop Pulse (deepfake and synthetic-voice detection), Pindrop Protect (near real-time fraud risk assessment), and Pindrop Passport (multifactor voice, device, and behavioral authentication, including VeriCall technology). Pindrop holds 300+ patents and integrates with contact-center and meeting platforms such as Amazon Connect, Genesys, Five9, NICE, Cisco Webex, Zoom, and Microsoft Teams. The company is an enterprise, sales-led vendor and does not publish a self-serve public developer portal or open API.
image: https://www.pindrop.com/wp-content/themes/pindrop-theme/assets/img/pindrop-logo-orange-no-space.svg
layout: provider
modified: '2026-07-20'
name: Pindrop Security
nav: Providers
network: true
overview: 'Pindrop Security is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Voice, Authentication, and Fraud Prevention.


  Pindrop Security''s developer surface includes support, engineering blog, privacy policy, signup flow, and 13 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 17.9
      score: 13.8
      weight: 0.15
    base: 18.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.01
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.0
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pindrop-security/pindrop-security-2026-09-02T151257.png
security:
- kind: domain-security
  name: Pindrop Security Domain Security
  slug: pindrop-security-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Pindrop Security Trust Center
  slug: pindrop-security-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA
slug: pindrop-security
tags:
- Company
- Security
- Voice
- Authentication
- Fraud Prevention
- Deepfake Detection
- Identity
- Biometrics
- Contact Center
website: https://www.pindrop.com/
---
