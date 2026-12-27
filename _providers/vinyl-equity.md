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
  url: https://www.vinylequity.com
- group: company
  title: ''
  type: Blog
  url: https://www.vinylequity.com/blog
- group: company
  title: ''
  type: Careers
  url: https://www.vinylequity.com/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vinylequity.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vinylequity.com/terms-and-conditions
- group: auth
  href: https://artifacts.apis.io/vinyl-equity/security/vinyl-equity-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/vinyl-equity-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vinyl-equity/security/vinyl-equity-trust-center.yml
  title: ''
  type: Compliance
  url: security/vinyl-equity-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vinyl-equity/security/vinyl-equity-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vinyl-equity-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vinyl-equity/security/vinyl-equity-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vinyl-equity-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vinyl-equity/security/vinyl-equity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vinyl-equity-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/vinyl-equity/terms/vinyl-equity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vinyl-equity-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vinyl-equity/privacy/vinyl-equity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vinyl-equity-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vinyl-equity/eligibility/vinyl-equity-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vinyl-equity-eligibility.yml
created: '2026-07-17'
description: Vinyl Equity is a modern transfer agency providing equity, cap-table, and shareholder-management software for private and public companies. Its platform covers registrar services, proxy and AGM (annual general meeting) management, and shareholder security, replacing legacy transfer-agent workflows with a modern web application. Surfaced as a portfolio company of Index Ventures and profiled in the API Evangelist network. No public developer API surface is documented at this time; the profile currently captures the company's security and compliance posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vinyl-equity.png
layout: provider
modified: '2026-07-21'
name: Vinyl Equity
nav: Providers
network: true
overview: 'Vinyl Equity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Business Applications, Transfer Agency, Cap Table, and Equity Management.


  Vinyl Equity''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 14.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.47
  coverage:
    artifact_dirs: 9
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
    operational_transparency: 9.5
  previous_composite: 16.5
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
screenshot: https://apis.io/screenshots/vinyl-equity/vinyl-equity-2026-09-02T165934.png
security:
- kind: domain-security
  name: Vinyl Equity Domain Security
  slug: vinyl-equity-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Vinyl Equity Vulnerability Disclosure
  slug: vinyl-equity-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Vinyl Equity Trust Center
  slug: vinyl-equity-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: vinyl-equity
tags:
- Company
- Business Applications
- Transfer Agency
- Cap Table
- Equity Management
- Shareholder-Management
- Proxy & AGM
- Fintech
website: https://www.vinylequity.com
---
