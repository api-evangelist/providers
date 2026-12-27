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
  href: https://artifacts.apis.io/envelop-risk/security/envelop-risk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/envelop-risk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/envelop-risk/security/envelop-risk-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/envelop-risk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/envelop-risk/security/envelop-risk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/envelop-risk-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/envelop-risk/well-known/envelop-risk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/envelop-risk-well-known.yml
- group: auth
  href: https://artifacts.apis.io/envelop-risk/well-known/envelop-risk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/envelop-risk-security.txt
- group: company
  title: ''
  type: Website
  url: https://www.enveloprisk.com/
- group: company
  title: ''
  type: Blog
  url: https://www.enveloprisk.com/resources/?_categories=blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.enveloprisk.com/privacy-policy/
- group: other
  href: https://artifacts.apis.io/envelop-risk/privacy/envelop-risk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/envelop-risk-privacy-policy.yml
created: '2026-07-17'
description: Envelop Risk is a technology-led reinsurance underwriting and analytics firm specializing in cyber and other complex, emerging risks. The company combines actuarial science, machine learning, and cyber threat intelligence to model, price, and underwrite cyber (re)insurance for insurers, MGAs, and capital-market partners. Its platforms include CyberTooth (cyber risk modeling and augmented underwriting), Cyber Threat Intelligence, Envelop Capital Markets, and Envelop Risk Solutions (product development, analytics, modeling support). Backed by SoftBank Vision Fund, Envelop Risk surpassed a $1bn gross-written-premium milestone. This API Evangelist profile was created as a portfolio-company lead; the company does not publish a public developer portal, API, or SDKs at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/envelop-risk.png
layout: provider
modified: '2026-07-19'
name: Envelop Risk
nav: Providers
network: true
overview: 'Envelop Risk is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Insurance, Reinsurance, and Cyber Risk.


  Envelop Risk''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.2
      facet: regulatory
      mean: 16.6
      score: 15.3
      weight: 0.15
    base: 9.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.88
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 8.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/envelop-risk/envelop-risk-2026-07-25T213445.png
security:
- kind: domain-security
  name: Envelop Risk Domain Security
  slug: envelop-risk-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Envelop Risk Vulnerability Disclosure
  slug: envelop-risk-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: envelop-risk
tags:
- Company
- Fintech
- Insurance
- Reinsurance
- Cyber Risk
- Underwriting
- Analytics
- Machine Learning
- Cyber Insurance
- Insurtech
website: https://www.enveloprisk.com/
---
