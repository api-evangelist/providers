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
- group: company
  title: ''
  type: Website
  url: https://www.clearballot.com/
- group: company
  title: ''
  type: About
  url: https://www.clearballot.com/about-us?hsLang=en
- group: other
  title: ''
  type: Products
  url: https://www.clearballot.com/products?hsLang=en
- group: operate
  title: ''
  type: Support
  url: https://www.clearballot.com/support?hsLang=en
- group: company
  title: ''
  type: Blog
  url: https://www.clearballot.com/news?hsLang=en
- group: operate
  title: ''
  type: Contact
  url: https://www.clearballot.com/company/contact?hsLang=en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clearballot.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clearballot.com/website-disclaimer-0
- group: auth
  href: https://artifacts.apis.io/clear-ballot/security/clear-ballot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clear-ballot-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/clear-ballot/security/clear-ballot-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clear-ballot-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.clearballot.com/vulnerability-disclosure
- group: commercial
  href: https://artifacts.apis.io/clear-ballot/terms/clear-ballot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clear-ballot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clear-ballot/privacy/clear-ballot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clear-ballot-privacy-policy.yml
created: '2026-07-17'
description: 'Clear Ballot Group, Inc. is an election technology company that builds transparent, verifiable voting systems for election administrators across the United States. Its flagship ClearVote platform spans vote-by-mail processing, in-person voting, ballot design, and independent post-election audit and results-verification software, alongside offerings for ranked-choice voting and elections-as-a-service. Clear Ballot operates as a closed, certified election-systems vendor rather than a public API platform, so this profile is identity- and security-focused: it captures the company''s public web presence, domain-security posture, and its published vulnerability-disclosure program. Surfaced as a portfolio company of Bessemer Venture Partners and enriched by the API Evangelist pipeline.'
image: https://www.clearballot.com/hubfs/raw_assets/public/Clear_ballot_December2021/images/logo.svg
layout: provider
modified: '2026-07-18'
name: Clear Ballot
nav: Providers
network: true
overview: 'Clear Ballot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Vertical Software, Election Technology, Voting Systems, and GovTech.


  Clear Ballot''s developer surface includes support, engineering blog, and 11 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.45
      facet: regulatory
      mean: 13.3
      score: 23.0
      weight: 0.15
    base: 11.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.78
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clear-ballot/clear-ballot-2026-07-25T205532.png
security:
- kind: domain-security
  name: Clear Ballot Domain Security
  slug: clear-ballot-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Clear Ballot Vulnerability Disclosure
  slug: clear-ballot-vulnerability-disclosure
  summary_line: contact published
slug: clear-ballot
tags:
- Company
- Vertical Software
- Election Technology
- Voting Systems
- GovTech
- Civic Technology
- Security
website: https://www.clearballot.com/
---
