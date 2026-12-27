---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
- description: Partner-facing REST API that provides full access to certifications and desktop security controls, allowing MSP partners to automate security workflows, integrate with other systems, and sync device s
  name: CyberSmart Ticketing API
  slug: cybersmart-ticketing-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://cybersmart.co.uk
- group: start
  title: ''
  type: DeveloperPortal
  url: https://support.cybersmart.co.uk/knowledgebase
- group: docs
  title: ''
  type: Documentation
  url: https://support.cybersmart.co.uk/knowledgebase/s/article/Ticketing-API-Explained
- group: operate
  title: ''
  type: Support
  url: https://support.cybersmart.co.uk
- group: company
  title: ''
  type: Blog
  url: https://cybersmart.co.uk/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://cybersmart.co.uk/plans/
- group: start
  title: ''
  type: SignUp
  url: https://cybersmart.co.uk/partners/partner-with-cybersmart/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cybersmart.co.uk/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cybersmart.co.uk/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cybersmart.co.uk
- group: design
  href: https://artifacts.apis.io/cybersmart/lifecycle/cybersmart-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cybersmart-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/cybersmart/authentication/cybersmart-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cybersmart-authentication.yml
- group: design
  href: https://artifacts.apis.io/cybersmart/conformance/cybersmart-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cybersmart-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.cybersmart.com
- group: auth
  href: https://artifacts.apis.io/cybersmart/security/cybersmart-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cybersmart-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cybersmart/security/cybersmart-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cybersmart-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cybersmart/security/cybersmart-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cybersmart-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cybersmart/security/cybersmart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cybersmart-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cybersmart/llms/cybersmart-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cybersmart-llms.txt
- group: commercial
  href: https://artifacts.apis.io/cybersmart/terms/cybersmart-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cybersmart-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cybersmart/privacy/cybersmart-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cybersmart-privacy-policy.yml
created: '2026-07-17'
description: CyberSmart is a UK-based cybersecurity platform for SMEs and the managed service providers (MSPs) that serve them, backed by Seedcamp. It automates security certification and continuous compliance — including government-backed Cyber Essentials, Cyber Essentials Plus, IASME and GDPR readiness — alongside device-level security monitoring, patch management, policy management, security awareness training, and cyber insurance. Partners integrate CyberSmart through its OAuth2-authenticated Ticketing API, which exposes certifications and desktop security controls so MSPs can automate workflows and sync device security and compliance data into their own systems. The company operates a four-tier partner program (Registered, Growth, Advanced, Strategic) and is independently certified to ISO/IEC 27001.
image: https://cybersmart.co.uk/wp-content/uploads/2026/05/cropped-favicon-512x512-1-192x192.png
layout: provider
modified: '2026-07-18'
name: CyberSmart
nav: Providers
network: true
overview: 'CyberSmart is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Compliance, Cyber Essentials, and Security Certification.


  CyberSmart''s developer surface includes documentation, support, engineering blog, pricing, signup flow, authentication, and 15 more developer resources.'
random_paper: 4
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.57
      facet: regulatory
      mean: 15.1
      score: 38.9
      weight: 0.15
    base: 26.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.48
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 30.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cybersmart/cybersmart-2026-07-25T211030.png
security:
- kind: authentication
  name: CyberSmart Authentication
  slug: cybersmart-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: CyberSmart Domain Security
  slug: cybersmart-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: CyberSmart Vulnerability Disclosure
  slug: cybersmart-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: CyberSmart Trust Center
  slug: cybersmart-trust-center
  summary_line: Cyber Essentials, Cyber Essentials Plus, ISO/IEC 27001, GDPR
slug: cybersmart
tags:
- Company
- Cybersecurity
- Compliance
- Cyber Essentials
- Security Certification
- MSP
- Device Security
- GDPR
- Small Business
website: https://cybersmart.co.uk
---
