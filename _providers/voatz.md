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
  url: https://voatz.com/
- group: company
  title: ''
  type: Blog
  url: https://voatz.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://voatz.com/contact/
- group: commercial
  title: ''
  type: Pricing
  url: https://forms.webvoatz.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://voatz.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://voatz.com/privacy/
- group: auth
  title: ''
  type: Security
  url: https://voatz.com/disclosure-policy/
- group: auth
  href: https://artifacts.apis.io/voatz/security/voatz-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/voatz-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/voatz/security/voatz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voatz-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/voatz/terms/voatz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/voatz-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/voatz/privacy/voatz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/voatz-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/voatz/eligibility/voatz-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/voatz-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/voatz/ai-preferences/voatz-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/voatz-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/voatz/data-license/voatz-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/voatz-data-license.yml
created: '2026-07-17'
description: Voatz is a remote voting technology company providing secure, mobile-based voting for public elections and organizational governance. Voters cast ballots from a smartphone, tablet, or web browser, with identity assured through hardware-backed authentication and biometric verification, ballots anchored to a permissioned blockchain, and a voter-verifiable paper audit trail produced for every vote. The platform pairs the voter-facing mobile app with an administrative dashboard for election officials and supports accessibility features for voters with disabilities. Voatz has run elections across seven countries for more than five million voters, with pilots and deployments for U.S. counties (West Virginia, Utah County, Denver), political parties, and international election authorities. The company is a Techstars-backed startup. Voatz publishes no public developer API; its surface is a security, audit, and disclosure program rather than an integration platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/voatz.png
layout: provider
modified: '2026-07-21'
name: Voatz
nav: Providers
network: true
overview: 'Voatz is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Voting, Elections, Mobile Voting, and Blockchain.


  Voatz''s developer surface includes engineering blog, support, pricing, and 11 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 13.3
      score: 24.1
      weight: 0.15
    base: 14.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.18
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 16.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/voatz/voatz-2026-09-02T170205.png
security:
- kind: domain-security
  name: Voatz Domain Security
  slug: voatz-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Voatz Vulnerability Disclosure
  slug: voatz-vulnerability-disclosure
  summary_line: Hackerone · contact published
slug: voatz
tags:
- Company
- Voting
- Elections
- Mobile Voting
- Blockchain
- Government
- Civic Technology
- Security
- Identity Verification
website: https://voatz.com/
---
