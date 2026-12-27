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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/zip-security/security/zip-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zip-security-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zipsec.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zipsec.com
- group: company
  title: ''
  type: Blog
  url: https://www.zipsec.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zipsec.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zipsecurity
- group: start
  title: ''
  type: SignUp
  url: https://www.zipsec.com/contact/get-a-quote
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zipsec.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zipsec.com/privacy
- group: commercial
  href: https://artifacts.apis.io/zip-security/terms/zip-security-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zip-security-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zip-security/privacy/zip-security-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zip-security-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zip-security/eligibility/zip-security-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zip-security-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zip-security/ai-preferences/zip-security-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zip-security-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zip-security/data-license/zip-security-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zip-security-data-license.yml
created: '2026-07-17'
description: Zip Security is a cloud-based security, IT, and compliance platform that automates identity management, device management (MDM for macOS, Windows, iOS, and Android), and endpoint threat detection for small and mid-sized businesses. It unifies tools such as Microsoft Intune, Jamf, and CrowdStrike behind a single dashboard, deploying frameworks, policies, and controls that are continuously enforced to help teams reach SOC 2, HIPAA, ISO 27001, CMMC, and PCI readiness, often within two weeks. Zip Security is backed by General Catalyst. This profile currently exposes no public developer API; it is tracked in the API Evangelist network as a company profile.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zip-security.png
layout: provider
modified: '2026-07-21'
name: Zip Security
nav: Providers
network: true
overview: 'Zip Security is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Compliance, and Endpoint Security.


  Zip Security''s developer surface includes documentation, engineering blog, signup flow, and 11 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 18.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.19
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 18.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zip-security/zip-security-2026-09-02T171756.png
security:
- kind: domain-security
  name: Zip Security Domain Security
  slug: zip-security-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zip-security
tags:
- Company
- Security
- Cybersecurity
- Compliance
- Endpoint Security
- Device Management
- Identity
- MDM
- Managed Security
website: https://www.zipsec.com
---
