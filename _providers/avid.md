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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides a unified entry point to Avid MediaCentral backend services via REST.
  name: MediaCentral Service Gateway
  slug: mediacentral-service-gateway
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/avid/changelog/avid-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/avid-changelog.yml
- group: auth
  href: https://artifacts.apis.io/avid/well-known/avid-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/avid-status-security.txt
- group: agent
  href: https://artifacts.apis.io/avid/well-known/avid-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/avid-well-known.yml
- group: other
  href: https://artifacts.apis.io/avid/hosts/avid-hosts.yml
  title: ''
  type: Hosts
  url: hosts/avid-hosts.yml
- group: other
  href: https://artifacts.apis.io/avid/vendors/avid-vendors.yml
  title: ''
  type: Vendors
  url: vendors/avid-vendors.yml
- group: build
  href: https://artifacts.apis.io/avid/packages/avid-packages.yml
  title: ''
  type: Packages
  url: packages/avid-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.avid.com/terms.html
- group: operate
  title: ''
  type: Support
  url: https://www.avid.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.avid.com/
- group: auth
  title: ''
  type: Security
  url: https://www.avid.com/security/vulnerability-disclosure
- group: build
  title: ''
  type: SDKs
  url: https://my.avid.com/cpp/sdk/apc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.avid.com/legal/privacy-policy-statement
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.avid.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.avid.com/learning/whats-new
- group: start
  title: ''
  type: GettingStarted
  url: https://www.avid.com/content-core/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://dev.avid.com/
- group: auth
  href: https://artifacts.apis.io/avid/security/avid-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/avid-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/avid/security/avid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.avid.com
- group: commercial
  href: https://artifacts.apis.io/avid/terms/avid-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/avid-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/avid/privacy/avid-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/avid-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/avid/eligibility/avid-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/avid-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/avid/data-license/avid-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/avid-data-license.yml
coverage:
  checked: '2026-09-26'
  detail: Developer portal provides HTML documentation but no OpenAPI/AsyncAPI/GraphQL spec is publicly available.
  evidence:
  - status: 200
    url: https://developer.avid.com/connector_api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-26'
description: Avid provides media creation and management solutions empowering audio, video, and broadcast professionals. Their platform includes MediaCentral, Content Core, and AI‑powered workflow tools used by millions of creators worldwide. Avid’s products support news, film, TV, music, and live events, earning multiple Emmy Awards and serving customers in over 60 countries.
image: https://edge.sitecorecloud.io/avidtech-d6a2e9a9/media/avidcom/home/home/og-avid-1200x630.jpg?h=630&iar=0&w=1200
layout: provider
modified: '2026-09-26'
name: Avid
nav: Providers
network: true
overview: 'Avid is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Software, Audio, and Video.


  Avid''s developer surface includes changelog, support, getting-started guide, documentation, and 19 more developer resources.'
random_paper: 20
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 26.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.76
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 67.9
    operational_transparency: 38.1
  previous_composite: 27.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/avid/avid-2026-10-11T101138.png
security:
- kind: domain-security
  name: Avid Domain Security
  slug: avid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Avid Vulnerability Disclosure
  slug: avid-vulnerability-disclosure
  summary_line: no policy recorded
slug: avid
tags:
- Company
- Media
- Software
- Audio
- Video
website: https://www.avid.com
---
