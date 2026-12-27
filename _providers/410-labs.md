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
  href: https://artifacts.apis.io/410-labs/security/410-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/410-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://410labs.com
- group: company
  title: Mailstrom
  type: Website
  url: https://mailstrom.co
- group: commercial
  title: ''
  type: Pricing
  url: https://mailstrom.co/pricing
- group: start
  title: ''
  type: Login
  url: https://mailstrom.co/login
- group: operate
  title: ''
  type: Support
  url: https://mailstrom.co/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mailstrom.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mailstrom.co/privacy
- group: commercial
  href: https://artifacts.apis.io/410-labs/terms/410-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/410-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/410-labs/privacy/410-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/410-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/410-labs/eligibility/410-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/410-labs-eligibility.yml
created: '2026-07-17'
description: 410 Labs is a lean product studio based in Baltimore, Maryland, founded in 2010 by Dave Troy and Matthew Koll with the mission of helping people communicate and access information in new and better ways. The company is best known for Mailstrom, a web-based inbox management and email cleanup tool that groups messages by sender, subject, time, and size so users can act on thousands of related emails at once across Gmail, Google Workspace, Outlook, Apple, AOL, Exchange, and any IMAP mail service. 410 Labs also built the Chuck iPhone app for fast on-the-go email triage, and earlier products Shortmail and Replyz. It is a consumer productivity software company that does not currently publish a public developer API; this profile captures its public web properties for the API Evangelist network. 410 Labs was surfaced as a portfolio company of 500 Global.
image: https://mailstrom.co/assets/og-image.png
layout: provider
modified: '2026-07-17'
name: 410 Labs
nav: Providers
network: true
overview: '410 Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email, Productivity, Inbox Management, and Email Cleanup.


  410 Labs'' developer surface includes pricing, support, and 9 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.3
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/410-labs/410-labs-2026-07-25T181157.png
security:
- kind: domain-security
  name: 410 Labs Domain Security
  slug: 410-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 410-labs
tags:
- Company
- Email
- Productivity
- Inbox Management
- Email Cleanup
- Consumer Software
website: https://410labs.com
---
