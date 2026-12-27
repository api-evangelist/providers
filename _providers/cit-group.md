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
  href: https://artifacts.apis.io/cit-group/security/cit-group-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cit-group-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cit-group/security/cit-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cit-group-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/citgroup
- group: company
  title: ''
  type: Website
  url: https://www.firstcitizens.com/commercial
- group: other
  title: ''
  type: Acquirer
  url: https://www.firstcitizens.com/
- group: other
  title: ''
  type: Acquisition Announcement
  url: https://www.firstcitizens.com/about-us/news/cit
- group: company
  title: ''
  type: Investor Relations
  url: https://ir.firstcitizens.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.firstcitizens.com/legal/web-privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.firstcitizens.com/legal/online-terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.firstcitizens.com/contact-us
created: '2026-03-23'
description: CIT Group was a US financial holding company providing commercial financing, equipment leasing, factoring, and middle-market banking services. CIT was acquired by First Citizens BancShares in January 2022 and has been integrated into First Citizens Bank as the Commercial Banking division. CIT Group does not maintain a public developer portal and never published general-purpose REST APIs; legacy customer integrations were delivered through file-based ACH/wire feeds, the OneWest online banking platform, and partner-mediated treasury connectivity. New API-based integrations for the combined institution are now exposed through First Citizens Bank.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cit-group.png
layout: provider
modified: '2026-04-23'
name: CIT Group
nav: Providers
network: true
overview: 'CIT Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Banking, Commercial Lending, Equipment Finance, Factoring, and Financial Services.


  CIT Group''s developer surface includes support and 9 more developer resources.'
press:
- date: ''
  title: First Citizens Completes Merger With CIT Group
  url: https://www.prnewswire.com/news-releases/first-citizens-completes-merger-with-cit-group-301453104.html
- date: ''
  title: Client First Citizens and CIT Group Announce Merger to ...
  url: https://www.smithlaw.com/newsroom/news/Client-First-Citizens-and-CIT-Group-Announce-Merger-to-Create-19th-Largest-Bank-in-U-S
- date: ''
  title: 2021 Press Releases
  url: https://www.fdic.gov/news/press-releases/2021
- date: ''
  title: 'Research Update: CIT Group Inc. Ratings Placed On'
  url: https://www.spglobal.com/ratings/en/regulatory/article/-/view/sourceId/11704974
- date: ''
  title: First Citizens rebrands CIT businesses, Discover launches ...
  url: https://www.americanbanker.com/list/first-citizens-rebrands-cit-businesses-discover-launches-new-campaign
random_paper: 2
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.03
      facet: regulatory
      mean: 20.4
      score: 13.5
      weight: 0.15
    base: 6.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.74
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 5.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cit-group/cit-group-2026-06-20T174413.png
security:
- kind: domain-security
  name: CIT Group Domain Security
  slug: cit-group-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: CIT Group Vulnerability Disclosure
  slug: cit-group-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: cit-group
tags:
- Banking
- Commercial Lending
- Equipment Finance
- Factoring
- Financial Services
- Leasing
- Fortune 1000
- Acquired
website: https://www.firstcitizens.com/commercial
---
