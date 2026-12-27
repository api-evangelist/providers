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
- group: company
  title: ''
  type: Blog
  url: https://www.anaqua.com/resources/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.anaqua.com/resources/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/anaqua/security/anaqua-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anaqua-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.anaqua.com/
- group: company
  title: ''
  type: Blog
  url: https://www.anaqua.com/resources/
- group: operate
  title: ''
  type: Support
  url: https://ace.anaqua.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.anaqua.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.anaqua.com/terms-and-conditions-of-use/
- group: commercial
  href: https://artifacts.apis.io/anaqua/terms/anaqua-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anaqua-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anaqua/privacy/anaqua-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anaqua-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anaqua/eligibility/anaqua-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anaqua-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/anaqua/ai-preferences/anaqua-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/anaqua-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/anaqua/data-license/anaqua-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/anaqua-data-license.yml
created: '2026-07-17'
description: Anaqua provides intellectual property management (IPMS) software and services for corporations and law firms, unifying patent, trademark, and broader IP portfolio operations through process automation, business intelligence, and analytics. Its AQX platform (AQX Corporate, AQX Law Firm, AQX Pharma) is complemented by PATTSY WAVE portfolio analytics, AcclaimIP patent search, ideaPoint innovation management, and IP services such as annuity, renewal, foreign filing, and docketing. Clients include Adidas, ARM, TSMC, and GSK. Backed by Insight Partners and Bessemer Venture Partners, Anaqua does not currently publish a public developer API or portal; integration is handled via its SeeUnity application-integration technology.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/anaqua.png
layout: provider
modified: '2026-10-06'
name: Anaqua
nav: Providers
network: true
overview: 'Anaqua is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud, Intellectual Property, IP Management, and Patents.


  Anaqua''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.0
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/anaqua/anaqua-2026-07-25T200155.png
security:
- kind: domain-security
  name: Anaqua Domain Security
  slug: anaqua-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: anaqua
tags:
- Company
- Cloud
- Intellectual Property
- IP Management
- Patents
- Trademarks
- Legal Tech
- Software-as-a-Service
- Innovation Management
website: https://www.anaqua.com/
---
