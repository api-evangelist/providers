---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/ottonova/security/ottonova-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ottonova-domain-security.yml
- group: company
  title: Website
  type: Website
  url: https://www.ottonova.de
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.ottonova.de/datenschutz
- group: commercial
  title: Legal Notice (Impressum)
  type: TermsOfService
  url: https://www.ottonova.de/impressum
- group: operate
  title: Support
  type: Support
  url: mailto:support@ottonova.de
- group: company
  title: Magazine (Blog)
  type: Blog
  url: https://www.ottonova.de/magazin
- group: company
  title: Careers
  type: Jobs
  url: https://www.ottonova.de/jobs
- group: auth
  href: https://artifacts.apis.io/ottonova/well-known/ottonova-security.txt
  title: security.txt
  type: SecurityTxt
  url: well-known/ottonova-security.txt
- group: agent
  href: https://artifacts.apis.io/ottonova/well-known/ottonova-well-known.yml
  title: Well-Known Endpoints
  type: WellKnown
  url: well-known/ottonova-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ottonova/security/ottonova-vulnerability-disclosure.yml
  title: Vulnerability Disclosure
  type: VulnerabilityDisclosure
  url: security/ottonova-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ottonova/security/ottonova-vulnerability-disclosure.yml
  title: Security Contact
  type: Security
  url: security/ottonova-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/ottonova/privacy/ottonova-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ottonova-privacy-policy.yml
created: '2026-07-17'
description: 'Ottonova is a Munich-based digital private health insurance provider (private Krankenversicherung) founded in 2015, positioned as "the insurance for the mobile age." It sells private full health insurance and supplementary dental and hospital coverage to consumers in Germany, delivering onboarding, claims, a concierge medical service and digital health records through its mobile app rather than through a public developer API. Ottonova is backed by venture investors including Earlybird and HV Capital and operates in the insurtech sector. This API Evangelist profile was created as a portfolio-lead stub and has been through one enrichment pass: probing confirmed a consumer web presence with a published RFC 9116 security.txt but no public API surface (no developer portal, OpenAPI, OAuth/OpenID metadata, or API catalog).'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ottonova.png
layout: provider
modified: '2026-07-20'
name: Ottonova
nav: Providers
network: true
overview: 'Ottonova is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurtech, Insurance, Health Insurance, and Private Health Insurance.


  Ottonova''s developer surface includes support, engineering blog, and 10 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 16.6
      score: 21.7
      weight: 0.15
    base: 11.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.48
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ottonova/ottonova-2026-08-07T191037.png
security:
- kind: domain-security
  name: Ottonova Domain Security
  slug: ottonova-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Ottonova Vulnerability Disclosure
  slug: ottonova-vulnerability-disclosure
  summary_line: Hackerone · contact published
slug: ottonova
tags:
- Company
- Insurtech
- Insurance
- Health Insurance
- Private Health Insurance
- Germany
- Fintech
website: https://www.ottonova.de
---
