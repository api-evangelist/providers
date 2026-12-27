---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Read-only, institution-scoped EDU API for career-services data: applications, appointments, career fairs, jobs, postings, qualifications, and meetings. Authenticates via x-api-key header; supports pag'
  name: Handshake EDU API
  slug: handshake-edu-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Blog
  url: https://joinhandshake.com/blog/our-team/
- group: company
  title: ''
  type: BlogRSS
  url: https://joinhandshake.com/api/blog/our-team/feed/
- group: company
  title: ''
  type: Website
  url: https://www.joinhandshake.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://edu-api.joinhandshake.com:444/
- group: docs
  title: ''
  type: Documentation
  url: https://support.joinhandshake.com/hc/en-us/sections/31055822163351-API
- group: docs
  title: ''
  type: APIReference
  url: https://support.joinhandshake.com/hc/en-us/articles/35762729693719-EDU-API-Endpoint-Definitions
- group: start
  title: ''
  type: GettingStarted
  url: https://support.joinhandshake.com/hc/en-us/articles/31061076506391-Getting-Started-with-EDU-API
- group: operate
  title: ''
  type: Support
  url: https://support.joinhandshake.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://joinhandshake.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.joinhandshake.com/access?user_type=employer
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://joinhandshake.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://joinhandshake.com/legal/tos/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.joinhandshake.com/
- group: operate
  href: https://artifacts.apis.io/handshake/changelog/handshake-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/handshake-changelog.yml
- group: design
  href: https://artifacts.apis.io/handshake/lifecycle/handshake-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/handshake-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/handshake/authentication/handshake-authentication.yml
  title: ''
  type: Authentication
  url: authentication/handshake-authentication.yml
- group: design
  href: https://artifacts.apis.io/handshake/conventions/handshake-conventions.yml
  title: ''
  type: Conventions
  url: conventions/handshake-conventions.yml
- group: auth
  href: https://artifacts.apis.io/handshake/security/handshake-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/handshake-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.joinhandshake.com/
- group: auth
  title: ''
  type: Security
  url: https://joinhandshake.com/security
- group: auth
  href: https://artifacts.apis.io/handshake/security/handshake-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/handshake-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/handshake/security/handshake-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/handshake-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/handshake/llms/handshake-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/handshake-llms.txt
- group: commercial
  href: https://artifacts.apis.io/handshake/terms/handshake-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/handshake-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/handshake/privacy/handshake-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/handshake-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/handshake/compliance/handshake-compliance.yml
  title: ''
  type: Attestations
  url: compliance/handshake-compliance.yml
- group: other
  href: https://artifacts.apis.io/handshake/eligibility/handshake-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/handshake-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/handshake/ai-preferences/handshake-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/handshake-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/handshake/data-license/handshake-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/handshake-data-license.yml
created: '2026-07-17'
description: 'Handshake (joinhandshake.com) is the early-career talent network that connects students and recent graduates with employers, alongside the higher-education Career Services teams that support them. For developers and institutional integrators, Handshake exposes the EDU API: a read-only, institution-scoped, versioned API for career-services data management and automation, covering applications, appointments, career fairs, jobs, postings, qualifications, and meetings. The EDU API is currently in beta and gated to Career Services partners, authenticates with an x-api-key header issued from the Developer Portal, and supports pagination, sorting, and delta fetching. Handshake was originally added to the API Evangelist network as a VC portfolio lead and has since been enriched from its public developer documentation, trust center, and status surfaces.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/handshake.png
layout: provider
modified: '2026-10-06'
name: Handshake
nav: Providers
network: true
overview: 'Handshake is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, Careers, Recruiting, and Higher Education.


  Handshake''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, signup flow, changelog, and 22 more developer resources.'
random_paper: 15
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 18.4
      score: 26.3
      weight: 0.15
    base: 34.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.26
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 38.1
  previous_composite: 35.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/handshake/handshake-2026-07-25T220619.png
security:
- kind: authentication
  name: Handshake Authentication
  slug: handshake-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Handshake Domain Security
  slug: handshake-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Handshake Vulnerability Disclosure
  slug: handshake-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Handshake Trust Center
  slug: handshake-trust-center
  summary_line: SOC 2 Type II, PCI DSS, TX-RAMP, UK Cyber Essentials, GDPR, CCPA, EU-U.S. Data Privacy Framework
slug: handshake
tags:
- Company
- Human Resources
- Careers
- Recruiting
- Higher Education
- Talent
- Students
- Job
website: https://www.joinhandshake.com/
---
