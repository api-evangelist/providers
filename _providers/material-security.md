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
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://material.security
- group: commercial
  title: ''
  type: Pricing
  url: https://material.security/pricing
- group: company
  title: ''
  type: Blog
  url: https://material.security/resources
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://material.security/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://material.security/license
- group: auth
  title: ''
  type: Security
  url: https://material.security/disclosure
- group: auth
  href: https://artifacts.apis.io/material-security/security/material-security-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/material-security-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/material-security/security/material-security-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/material-security-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.material.security/
- group: auth
  href: https://artifacts.apis.io/material-security/security/material-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/material-security-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/material-security/llms/material-security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/material-security-llms.txt
- group: other
  href: https://artifacts.apis.io/material-security/privacy/material-security-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/material-security-privacy-policy.yml
created: '2026-07-17'
description: Material Security is a cloud workspace security platform for Google Workspace and Microsoft 365. It connects via API (not an inline gateway) to give security teams unified detection and response across email, accounts and identity, and sensitive data — protecting against advanced email threats and phishing, preventing risky file sharing while automatically classifying sensitive data, and detecting account takeover and identity threats. Material is a private company backed by Andreessen Horowitz (a16z) and Amplify Partners.
image: https://cdn.prod.website-files.com/6682b00a6109ac1e9f6b632d/6a48645adb4c0f8d9ede9b4e_material-security-open-graph.png
layout: provider
modified: '2026-07-20'
name: Material Security
nav: Providers
network: true
overview: 'Material Security is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Email Security, Cloud Workspace Security, and Data Security.


  Material Security''s developer surface includes pricing, engineering blog, and 10 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 15.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.63
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 17.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/material-security/material-security-2026-07-25T230405.png
security:
- kind: domain-security
  name: Material Security Domain Security
  slug: material-security-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Material Security Vulnerability Disclosure
  slug: material-security-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Material Security Trust Center
  slug: material-security-trust-center
  summary_line: SOC 2, GDPR
slug: material-security
tags:
- Company
- Security
- Email Security
- Cloud Workspace Security
- Data Security
- Identity
- Detection and Response
- Google Workspace
- Microsoft 365
website: https://material.security
---
