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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.iflockconsulting.com/terms-of-service-black-friday-cybersecurity-special
- group: other
  href: https://artifacts.apis.io/iflock-security-consulting/hosts/iflock-security-consulting-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/iflock-security-consulting-hosts.yml
- group: other
  href: https://artifacts.apis.io/iflock-security-consulting/vendors/iflock-security-consulting-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/iflock-security-consulting-vendors.yml
- group: auth
  href: https://artifacts.apis.io/iflock-security-consulting/security/iflock-security-consulting-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iflock-security-consulting-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iflockconsulting.com
- group: company
  title: ''
  type: Blog
  url: https://www.iflockconsulting.com/blog?hsLang=en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iflockconsulting.com/privacy-policy?hsLang=en
- group: operate
  title: ''
  type: Contact
  url: https://www.iflockconsulting.com/contact-us?hsLang=en
coverage:
  checked: '2026-12-23'
  detail: The provider offers security consulting services and does not expose any API surface.
  evidence:
  - status: 200
    url: https://iflockconsulting.com
  reason: not-a-software-company
  state: none
created: '2026-12-03'
description: iFlock Security Consulting provides offensive security testing, penetration testing, PCI compliance, phishing campaign services, and other cybersecurity assessments for organizations seeking to identify and remediate vulnerabilities. Their team of certified professionals offers tailored security solutions, including vulnerability management, compliance risk assessments, and managed security services. Clients can contact them via phone or email for a no‑obligation security assessment, and the firm emphasizes protecting businesses as if they were its own.
layout: provider
modified: '2026-12-03'
name: iFlock Security Consulting
nav: Providers
network: true
overview: 'iFlock Security Consulting is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Penetration Testing, Compliance, and Managed Service.


  iFlock Security Consulting''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.66
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.8
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iflock-security-consulting/iflock-security-consulting-2026-12-08T215916.png
security:
- kind: domain-security
  name: iFlock Security Consulting Domain Security
  slug: iflock-security-consulting-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: iflock-security-consulting
tags:
- Company
- Cybersecurity
- Penetration Testing
- Compliance
- Managed Service
website: https://iflockconsulting.com
---
