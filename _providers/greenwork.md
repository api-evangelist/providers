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
  url: https://joingreenwork.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.joingreenwork.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.joingreenwork.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:help@joingreenwork.com
- group: start
  title: ''
  type: Login
  url: https://www.onsitepro.co/dashboard
- group: auth
  href: https://artifacts.apis.io/greenwork/security/greenwork-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/greenwork-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/greenwork/security/greenwork-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/greenwork-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.joingreenwork.com/security
- group: commercial
  href: https://artifacts.apis.io/greenwork/terms/greenwork-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/greenwork-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/greenwork/privacy/greenwork-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/greenwork-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/greenwork/eligibility/greenwork-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/greenwork-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/greenwork/ai-preferences/greenwork-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/greenwork-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/greenwork/data-license/greenwork-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/greenwork-data-license.yml
created: '2026-07-17'
description: 'Greenwork builds software for the HVAC (heating, ventilation, and air conditioning) industry and is backed by GV (Google Ventures). Its flagship product, Onsite Pro, is a digital pricebook and proposal platform for HVAC distributors and their dealers: it replaces Excel and PDF catalogs with searchable product data, automated AHRI equipment matchups, incentive and rebate application, and one-click proposal generation, while giving distributors visibility into dealer catalog performance, win rates, and share of wallet. Greenwork does not currently publish a public developer API, SDKs, or API documentation; this profile captures the company identity and its public web and security posture for the API Evangelist network.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/greenwork.png
layout: provider
modified: '2026-07-19'
name: Greenwork
nav: Providers
network: true
overview: 'Greenwork is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, HVAC, Distribution, and Pricebook.


  Greenwork''s developer surface includes support and 12 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 10.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.43
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/greenwork/greenwork-2026-07-25T220320.png
security:
- kind: domain-security
  name: Greenwork Domain Security
  slug: greenwork-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Greenwork Vulnerability Disclosure
  slug: greenwork-vulnerability-disclosure
  summary_line: contact published
slug: greenwork
tags:
- Company
- Enterprise
- HVAC
- Distribution
- Pricebook
- Proposals
- Contractor Software
- Field Service Management
- Software-as-a-Service
website: https://joingreenwork.com
---
