---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Customer-facing REST API for the Medigate (now Claroty xDome for Healthcare) device-security platform. Documents two versions — V1 (HTTP basic auth) and V2 (API token) — used to pull the Device List, '
  name: Medigate API
  slug: medigate-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://claroty.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.medigate.io/docs
- group: auth
  href: https://artifacts.apis.io/medigate/authentication/medigate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/medigate-authentication.yml
- group: design
  href: https://artifacts.apis.io/medigate/lifecycle/medigate-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/medigate-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/medigate/security/medigate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medigate-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/medigate/security/medigate-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/medigate-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://web-assets.claroty.com/team82-disclosure-policy.pdf
- group: auth
  href: https://artifacts.apis.io/medigate/security/medigate-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/medigate-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://claroty.com/trust
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://claroty.com/privacy-policy
created: '2026-07-17'
description: Medigate was a healthcare IoT / connected-medical-device cybersecurity company (headquartered in Brooklyn, NY, backed by Partech and others) that built the first security platform dedicated to healthcare IoT — device discovery, risk assessment, and clinically-aware network segmentation for hospitals. Claroty completed its acquisition of Medigate on 2022-01-10 and folded the product into "Claroty xDome for Healthcare"; the standalone brand is retired and medigate.io now redirects to claroty.com. A residual customer-facing REST API remains live at api.medigate.io (with a password-gated interactive reference at api.medigate.io/docs) that integrations use to pull device inventory, device groups, and device risk scores.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/medigate.png
layout: provider
modified: '2026-07-20'
name: Medigate
nav: Providers
network: true
overview: 'Medigate is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure Saas, Cybersecurity, Healthcare, and Medical Devices.


  Medigate''s developer surface includes API reference, authentication, and 8 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 12.1
      score: 21.9
      weight: 0.15
    base: 15.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.31
  coverage:
    artifact_dirs: 6
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.1
    discoverability: 73.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/medigate/medigate-2026-08-07T172351.png
security:
- kind: authentication
  name: Medigate Authentication
  slug: medigate-authentication
  summary_line: http/apiKey · 2 schemes
- kind: domain-security
  name: Medigate Domain Security
  slug: medigate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Medigate Vulnerability Disclosure
  slug: medigate-vulnerability-disclosure
  summary_line: disclosure policy published
- kind: trust-center
  name: Medigate Trust Center
  slug: medigate-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR, CSA STAR
slug: medigate
tags:
- Company
- Infrastructure Saas
- Cybersecurity
- Healthcare
- Medical Devices
- IoT
- Device Security
- Network Security
website: https://claroty.com/
---
