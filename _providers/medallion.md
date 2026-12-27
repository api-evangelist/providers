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
  url: https://www.medallion.co
- group: operate
  title: ''
  type: Support
  url: https://support.medallion.co/en/
- group: company
  title: ''
  type: Blog
  url: https://www.medallion.co/resources/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.medallion.co/pricing
- group: start
  title: ''
  type: Login
  url: https://app.medallion.co/login/auth0
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.medallion.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.medallion.co/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://www.medallion.co/compliance
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.medallion.co/
- group: design
  href: https://artifacts.apis.io/medallion/conformance/medallion-conformance.yml
  title: ''
  type: Conformance
  url: conformance/medallion-conformance.yml
- group: auth
  href: https://artifacts.apis.io/medallion/security/medallion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medallion-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/medallion/terms/medallion-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/medallion-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/medallion/privacy/medallion-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/medallion-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/medallion/compliance/medallion-compliance.yml
  title: ''
  type: Attestations
  url: compliance/medallion-compliance.yml
- group: other
  href: https://artifacts.apis.io/medallion/eligibility/medallion-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/medallion-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/medallion/data-license/medallion-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/medallion-data-license.yml
created: '2026-07-17'
description: Medallion is an AI-powered healthcare operations platform for provider credentialing, enrollment, and licensing, operated by FirstLayerAI, Inc. It positions itself as the AI operations partner powering healthcare's first real-time CVO (Credentialing Verification Organization), NCQA-certified, and serves provider groups, payers, health systems, RCM organizations, and digital health companies. Capabilities span provider data management, delegated credentialing, roster management, privileging, cross-state licensing, ongoing credential monitoring, and CredAlliance, its proprietary payer clearinghouse. Medallion is SOC 2 compliant and publishes a Trust Center. As of this profile there is no public developer API surface; enrichment captured the company's identity, compliance posture, and domain security.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/medallion.png
layout: provider
modified: '2026-07-20'
name: Medallion
nav: Providers
network: true
overview: 'Medallion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Healthcare, Credentialing, and Provider Data.


  Medallion''s developer surface includes support, engineering blog, pricing, and 13 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 12.1
      score: 17.0
      weight: 0.15
    base: 22.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.06
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 23.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/medallion/medallion-2026-08-07T172320.png
security:
- kind: domain-security
  name: Medallion Domain Security
  slug: medallion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Medallion Trust Center
  slug: medallion-trust-center
  summary_line: SOC 2, NCQA Certified for Credentialing
slug: medallion
tags:
- Company
- Enterprise
- Healthcare
- Credentialing
- Provider Data
- Licensing
- Payer Enrollment
- Compliance
website: https://www.medallion.co
---
