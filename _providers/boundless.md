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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.boundless.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/boundless/security/boundless-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boundless-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/boundless/security/boundless-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/boundless-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.boundless.com/security
- group: company
  title: ''
  type: Website
  url: https://www.boundless.com
- group: company
  title: ''
  type: Blog
  url: https://www.boundless.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.boundless.com/contact
- group: start
  title: ''
  type: Login
  url: https://www.boundless.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.boundless.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.boundless.com/privacy
- group: commercial
  href: https://artifacts.apis.io/boundless/terms/boundless-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/boundless-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/boundless/privacy/boundless-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/boundless-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/boundless/compliance/boundless-compliance.yml
  title: ''
  type: Attestations
  url: compliance/boundless-compliance.yml
- group: other
  href: https://artifacts.apis.io/boundless/eligibility/boundless-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/boundless-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/boundless/ai-preferences/boundless-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/boundless-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/boundless/data-license/boundless-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/boundless-data-license.yml
created: '2026-07-17'
description: Boundless is a Seattle-based technology-enabled immigration company that pairs an intuitive online platform with licensed immigration attorneys to help individuals and businesses navigate U.S. immigration. Its consumer products cover family-based green cards, marriage and fiancé (K-1) visas, naturalization and citizenship, and employment-based visas such as H-1B, EB-1, O-1, and E-2, while its business offering adds corporate case management, workflow automation, employee engagement, compliance management, HR-system integration, and global mobility support for immigration teams. Boundless is backed by Foundry Group and Seedcamp. No public developer API, documentation portal, or SDKs are published at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/boundless.png
layout: provider
modified: '2026-10-06'
name: Boundless
nav: Providers
network: true
overview: 'Boundless is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Immigration Tech, Immigration, Legal Tech, and Visa.


  Boundless'' developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 18.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.19
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/boundless/boundless-2026-07-25T203646.png
security:
- kind: domain-security
  name: Boundless Domain Security
  slug: boundless-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Boundless Trust Center
  slug: boundless-trust-center
  summary_line: SOC 2
slug: boundless
tags:
- Company
- Immigration Tech
- Immigration
- Legal Tech
- Visa
- Green Cards
- Citizenship
- Global Mobility
- Case Management
website: https://www.boundless.com
---
