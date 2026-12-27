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
  type: Blog
  url: https://www.rebtel.com/en/news
- group: company
  title: ''
  type: Website
  url: https://www.rebtel.com/en/
- group: operate
  title: ''
  type: Support
  url: https://www.rebtel.com/en/help/overview/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rebtel.com/en/legal-information/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rebtel.com/en/legal-information/about-cookies/
- group: agent
  href: https://artifacts.apis.io/rebtel/well-known/rebtel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rebtel-well-known.yml
- group: auth
  href: https://artifacts.apis.io/rebtel/well-known/rebtel-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rebtel-security.txt
- group: auth
  href: https://artifacts.apis.io/rebtel/security/rebtel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rebtel-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rebtel/security/rebtel-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rebtel-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.rebtel.com/.well-known/security.txt
- group: commercial
  href: https://artifacts.apis.io/rebtel/terms/rebtel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rebtel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rebtel/privacy/rebtel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rebtel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rebtel/eligibility/rebtel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rebtel-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rebtel/ai-preferences/rebtel-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rebtel-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rebtel/data-license/rebtel-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rebtel-data-license.yml
created: '2026-07-17'
description: Rebtel is a Swedish international communications company (Rebtel Networks AB, registered 556680-3622, headquartered in Stockholm) serving the world's roughly two billion international migrants with low-cost international calling, mobile top-up / airtime recharge, and calling cards delivered through its iOS and Android apps. It routes calls over optimized local phone lines to keep prices low. Backed by Balderton Capital and Index Ventures. Rebtel exposes no public developer API or SDK program; this profile captures the company's public web, legal, support, and security.txt surface for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rebtel.png
layout: provider
modified: '2026-10-06'
name: rebtel
nav: Providers
network: true
overview: 'rebtel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telecommunications, VoIP, International Calling, and Mobile Top-Up.


  rebtel''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 20.4
      score: 18.7
      weight: 0.15
    base: 13.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.97
  coverage:
    artifact_dirs: 11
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
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 13.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rebtel/rebtel-2026-09-02T153032.png
security:
- kind: domain-security
  name: rebtel Domain Security
  slug: rebtel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: rebtel Vulnerability Disclosure
  slug: rebtel-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: rebtel
tags:
- Company
- Telecommunications
- VoIP
- International Calling
- Mobile Top-Up
- Remittances
- Consumer
- Messaging
- Sweden
website: https://www.rebtel.com/en/
---
