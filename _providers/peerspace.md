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
  type: BlogRSS
  url: https://www.peerspace.com/resources/feed/
- group: company
  title: ''
  type: Website
  url: https://www.peerspace.com
- group: operate
  title: ''
  type: Support
  url: https://support.peerspace.com/hc/en-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.peerspace.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.peerspace.com/resources
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/peerspace
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.peerspace.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.peerspace.com/legal/privacy
- group: start
  title: ''
  type: SignUp
  url: https://www.peerspace.com/host
- group: auth
  href: https://artifacts.apis.io/peerspace/security/peerspace-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/peerspace-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://peerspace.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/peerspace/security/peerspace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peerspace-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/peerspace/well-known/peerspace-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/peerspace-well-known.yml
- group: auth
  href: https://artifacts.apis.io/peerspace/well-known/peerspace-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/peerspace-security.txt
- group: commercial
  href: https://artifacts.apis.io/peerspace/terms/peerspace-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/peerspace-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/peerspace/privacy/peerspace-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/peerspace-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/peerspace/eligibility/peerspace-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/peerspace-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/peerspace/ai-preferences/peerspace-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/peerspace-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/peerspace/data-license/peerspace-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/peerspace-data-license.yml
created: '2026-07-17'
description: Peerspace is an online marketplace for booking unique venues and spaces by the hour — event spaces, meeting rooms, photo and film studios, production locations, and unconventional rooms and residences — connecting space owners (hosts) with people who need distinctive locations for events, meetings, photo shoots, and productions. Surfaced as a portfolio company of gv and added to the API Evangelist network. Peerspace operates a consumer marketplace with web and mobile apps but does not publish a public developer API; this profile captures its public identity, security posture, and legal and support surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/peerspace.png
layout: provider
modified: '2026-10-06'
name: Peerspace
nav: Providers
network: true
overview: 'Peerspace is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Marketplace, Venues, and Event Spaces.


  Peerspace''s developer surface includes support, engineering blog, signup flow, and 16 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 15.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.0
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 17.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/peerspace/peerspace-2026-09-02T150947.png
security:
- kind: domain-security
  name: Peerspace Domain Security
  slug: peerspace-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Peerspace Vulnerability Disclosure
  slug: peerspace-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: peerspace
tags:
- Company
- Consumer
- Marketplace
- Venues
- Event Spaces
- Booking
- Travel
- Real Estate
website: https://www.peerspace.com
---
