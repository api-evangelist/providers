---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Platform-agnostic REST API for bi-directional task synchronization between Cynomi and any PSA or ticketing system — push remediation tasks from Cynomi and pull status updates back to keep both systems
  name: Cynomi Public API
  slug: cynomi-public-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://cynomi.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cynomi.com/platform/integrations/public-api/
- group: docs
  title: ''
  type: Documentation
  url: https://cynomi.com/platform/integrations/
- group: company
  title: ''
  type: Blog
  url: https://cynomi.com/blog/
- group: start
  title: ''
  type: Login
  url: https://cynomi.com/product-login/
- group: commercial
  title: ''
  type: Pricing
  url: https://cynomi.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cynomi.com/eula/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cynomi.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://cynomi.com/academy/
- group: company
  title: ''
  type: Partners
  url: https://partners.cynomi.com/
- group: auth
  href: https://artifacts.apis.io/cynomi/authentication/cynomi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cynomi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cynomi/scopes/cynomi-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cynomi-scopes.yml
- group: agent
  href: https://artifacts.apis.io/cynomi/well-known/cynomi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cynomi-well-known.yml
- group: design
  href: https://artifacts.apis.io/cynomi/conventions/cynomi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cynomi-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cynomi/security/cynomi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cynomi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cynomi/security/cynomi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cynomi-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://cynomi.com/security/
- group: agent
  href: https://artifacts.apis.io/cynomi/llms/cynomi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cynomi-llms.txt
- group: commercial
  href: https://artifacts.apis.io/cynomi/terms/cynomi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cynomi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cynomi/privacy/cynomi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cynomi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cynomi/compliance/cynomi-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cynomi-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/cynomi/data-license/cynomi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cynomi-data-license.yml
created: '2026-07-17'
description: Cynomi is an AI-powered, automated virtual CISO (vCISO) platform built for MSPs, MSSPs, and cybersecurity consultancies to deliver scalable security and compliance services to their clients. The platform automates risk assessments, generates tailored security policies and prioritized remediation plans, and maps controls to leading frameworks including NIST CSF, ISO 27001, SOC 2, PCI DSS, GDPR, NIS2, and HIPAA, tracking security posture over time. Cynomi exposes a platform-agnostic Public API for bi-directional task synchronization with any PSA or ticketing system (ConnectWise, ServiceNow, Autotask, HaloPSA, Kaseya, NinjaOne, Atera), pushing remediation tasks out and pulling status updates back, alongside pre-built integrations with vulnerability scanners (Tenable, Qualys, Rapid7, CrowdStrike, SentinelOne) and cloud security tools. Authentication is handled through an Auth0 tenant using OAuth 2.0 / OpenID Connect. Cynomi is backed by Canaan Partners and Insight Partners.
image: https://cynomi.com/wp-content/uploads/2026/04/Share-image.png
layout: provider
modified: '2026-07-18'
name: Cynomi
nav: Providers
network: true
overview: 'Cynomi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Security, Compliance, and vCISO.


  Cynomi''s developer surface includes documentation, engineering blog, pricing, support, authentication, and 17 more developer resources.'
random_paper: 15
scopes:
- name: Cynomi Scopes
  scope_count: 11
  slug: cynomi-scopes
  summary_line: 11 scopes · authorizationCode
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 27.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.62
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 29.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cynomi/cynomi-2026-07-25T211052.png
security:
- kind: authentication
  name: Cynomi Authentication
  slug: cynomi-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Cynomi Domain Security
  slug: cynomi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Cynomi Trust Center
  slug: cynomi-trust-center
  summary_line: SOC 2 Type II, ISO 27001, GDPR, HIPAA
slug: cynomi
tags:
- Company
- Cybersecurity
- Security
- Compliance
- vCISO
- Risk Management
- GRC
- MSP
- MSSP
- Vulnerability Management
website: https://cynomi.com/
---
