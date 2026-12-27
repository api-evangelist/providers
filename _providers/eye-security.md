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
- group: auth
  href: https://artifacts.apis.io/eye-security/security/eye-security-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eye-security-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.eye.security/responsible-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/eye-security/security/eye-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eye-security-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eye.security/
- group: start
  title: ''
  type: Portal
  url: https://portal.eye.security/
- group: start
  title: ''
  type: Login
  url: https://portal.eye.security/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.eye.security/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.eye.security/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eye.security/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.eye.security/contact
- group: auth
  title: ''
  type: SecurityTxt
  url: https://www.eye.security/.well-known/security.txt
- group: agent
  href: https://artifacts.apis.io/eye-security/well-known/eye-security-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eye-security-well-known.yml
- group: other
  href: https://artifacts.apis.io/eye-security/privacy/eye-security-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eye-security-privacy-policy.yml
created: '2026-07-17'
description: Eye Security is a European cybersecurity company providing managed detection and response (MDR) and managed XDR for mid-market organizations across logistics, manufacturing, healthcare, and professional services. It combines AI-driven threat detection with a 24/7 Security Operations Center (SOC), incident response and threat hunting, security awareness training, EU-native log retention, and integrated cyber insurance. Headquartered in Europe with an EU-focused stance on compliance and data residency, Eye positions itself as enterprise-grade security made for the mid-market. This API Evangelist profile tracks the company's public developer, security, and product surface.
image: https://www.eye.security/favicon.ico
layout: provider
modified: '2026-07-19'
name: Eye Security
nav: Providers
network: true
overview: 'Eye Security is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Managed Detection and Response, Managed XDR, and Security Operations Center.


  Eye Security''s developer surface includes developer portal, pricing, engineering blog, support, and 9 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 16.6
      score: 14.0
      weight: 0.15
    base: 9.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.94
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 8.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eye-security/eye-security-2026-07-25T214209.png
security:
- kind: domain-security
  name: Eye Security Domain Security
  slug: eye-security-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Eye Security Vulnerability Disclosure
  slug: eye-security-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: eye-security
tags:
- Company
- Cybersecurity
- Managed Detection and Response
- Managed XDR
- Security Operations Center
- Incident Response
- Cyber Insurance
- Threat Hunting
- Europe
website: https://www.eye.security/
---
