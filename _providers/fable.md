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
- group: auth
  href: https://artifacts.apis.io/fable/security/fable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fable-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fablesecurity.com/
- group: company
  title: ''
  type: Blog
  url: https://fablesecurity.com/resources/
- group: operate
  title: ''
  type: ChangeLog
  url: https://fablesecurity.com/resources/changelog/
- group: operate
  href: https://artifacts.apis.io/fable/changelog/fable-changelog.yml
  title: Fable Security changelog (harvested)
  type: ChangeLog
  url: changelog/fable-changelog.yml
- group: start
  title: ''
  type: Login
  url: https://app.fablesecurity.com/sign-in/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fablesecurity.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fablesecurity.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/fable/terms/fable-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fable-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fable/privacy/fable-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fable-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fable/eligibility/fable-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fable-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/fable/data-license/fable-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fable-data-license.yml
created: '2026-07-17'
description: Fable Security is an AI-powered human risk management (HRM) platform that helps security teams reduce incidents by changing employee behavior. It combines behavioral interventions (targeted nudges and AI-generated content), phishing simulations, short-form video awareness briefings, and human-risk reporting into a single platform positioned as a modern replacement for legacy security-awareness training. Fable's AI Studio, Composer, and Briefing Agent generate custom video and audio content - including deepfake and voice-fake simulations - and produce audience-targeted briefings from emerging threats in minutes. The platform reports on human risk and compliance across the workforce and integrates with an organization's identity framework, workspace, and security tooling. Fable serves healthcare, financial services, and technology customers including Sisense, SanDisk, Red Hat, PennyMac, Genesys, and Dayton Children's Hospital, and is backed by Greylock and Techstars.
image: https://fablesecurity.com/wp-content/uploads/2026/06/open-graph-JUN26.jpg
layout: provider
modified: '2026-07-19'
name: Fable
nav: Providers
network: true
overview: 'Fable is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Security Awareness, Human Risk Management, and Phishing Simulation.


  Fable''s developer surface includes engineering blog, changelog, and 10 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 15.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.45
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 14.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fable/fable-2026-07-25T214111.png
security:
- kind: domain-security
  name: Fable Domain Security
  slug: fable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fable
tags:
- Company
- Cybersecurity
- Security Awareness
- Human Risk Management
- Phishing Simulation
- Security Training
- Compliance
- Artificial Intelligence
website: https://fablesecurity.com/
---
