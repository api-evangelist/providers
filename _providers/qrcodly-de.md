---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.qrcodly.de/api/v1
  baseurl_source: declared
  description: Retrieve click analytics for short URLs including pageviews, visitor counts, browser/OS/device/country breakdowns, and time-series data.
  name: QRcodly Analytics API
  slug: qrcodly-de-analytics-api
- baseURL: https://api.qrcodly.de/api/v1
  baseurl_source: declared
  description: Publicly accessible endpoints that do not require authentication.
  name: QRcodly Public API
  slug: qrcodly-de-public-api
- baseURL: https://api.qrcodly.de/api/v1
  baseurl_source: declared
  description: Manage shareable public links for QR codes. Create a share link to let anyone view and optionally download a QR code without authentication.
  name: QRcodly QR Code Sharing API
  slug: qrcodly-de-qr-code-sharing-api
- baseURL: https://api.qrcodly.de/api/v1
  baseurl_source: declared
  description: 'Create, read, update, and delete QR codes. Supports 11 content types: URL, Text, WiFi, vCard, Email, Location, Event, EPC (SEPA payment), Phone, SMS, and WhatsApp. Dynamic QR codes (URL type with isDy'
  name: QRcodly QR Codes API
  slug: qrcodly-de-qr-codes-api
- baseURL: https://api.qrcodly.de/api/v1
  baseurl_source: declared
  description: Create and manage standalone short URLs (not linked to QR codes). Each short URL gets a unique 5-character code and supports click analytics, custom domains, and active/inactive toggling.
  name: QRcodly Short URLs API
  slug: qrcodly-de-short-urls-api
- baseURL: https://api.qrcodly.de/api/v1
  baseurl_source: declared
  description: Organize QR codes and short URLs with colored tags. Tags can be assigned to both QR codes and short URLs for filtering and grouping.
  name: QRcodly Tags API
  slug: qrcodly-de-tags-api
- baseURL: https://api.qrcodly.de/api/v1
  baseurl_source: declared
  description: Save and reuse QR code styling configurations as templates. Includes predefined templates available to all users and custom user-created templates.
  name: QRcodly Templates API
  slug: qrcodly-de-templates-api
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/qrcodly-de/plans/qrcodly-de-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qrcodly-de-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/qrcodly-de/rules/qrcodly-de-rules.yml
  title: ''
  type: Spectral
  url: rules/qrcodly-de-rules.yml
- group: design
  href: https://artifacts.apis.io/qrcodly-de/vocabulary/qrcodly-de-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/qrcodly-de-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/qrcodly-de/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/qrcodly-de/changelog/qrcodly-de-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/qrcodly-de-changelog.yml
- group: design
  href: https://artifacts.apis.io/qrcodly-de/errors/qrcodly-de-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/qrcodly-de-problem-types.yml
- group: design
  href: https://artifacts.apis.io/qrcodly-de/conformance/qrcodly-de-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qrcodly-de-conformance.yml
- group: other
  href: https://artifacts.apis.io/qrcodly-de/hosts/qrcodly-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qrcodly-de-hosts.yml
- group: other
  href: https://artifacts.apis.io/qrcodly-de/vendors/qrcodly-de-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qrcodly-de-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.qrcodly.de/products/url-shortener/developers
- group: auth
  href: https://artifacts.apis.io/qrcodly-de/authentication/qrcodly-de-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qrcodly-de-authentication.yml
- group: auth
  href: https://artifacts.apis.io/qrcodly-de/security/qrcodly-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qrcodly-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qrcodly.de/
- group: docs
  title: ''
  type: Documentation
  url: https://www.qrcodly.de/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.qrcodly.de/api/v1/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://www.qrcodly.de/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.qrcodly.de/plans
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.qrcodly.de/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qrcodly.de/privacy-policy
created: '2026-11-22'
description: QRcodly provides a free QR Code Generator and URL Shortener platform, offering unlimited static and dynamic QR codes without watermarks or usage limits. Based in Germany, the service includes analytics, custom branding, and integrations for various use cases such as restaurants, retail, events, real‑estate, education, and marketing. Users can manage codes via a dashboard, access API documentation, and upgrade to Pro features for advanced tracking and customization.
image: https://www.qrcodly.de/og-image.webp
layout: provider
modified: '2026-11-22'
name: QRcodly
nav: Providers
network: true
overview: 'QRcodly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Analytics API, Public API, QR Code Sharing API, and 4 more. Tagged areas include QR Codes, URL Shorteners, Analytics, and Open Source.


  The QRcodly catalog on APIs.io includes 1 Spectral governance ruleset.


  QRcodly''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, and 13 more developer resources.'
plans:
- name: QRcodly Plans Pricing
  plan_count: 2
  slug: qrcodly-de-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: QRcodly API Rules
  rule_count: 58
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 6
  slug: qrcodly-de-rules
score:
  band: developing
  composite: 43.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.45
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.8
    catalog_earned_first_party: 8.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 58.4
    developer_ergonomics: 50.6
    discoverability: 57.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: QRcodly Authentication
  slug: qrcodly-de-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: QRcodly Domain Security
  slug: qrcodly-de-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: qrcodly-de-create-and-retrieve-qr-code
  slug: qrcodly-de-create-and-retrieve-qr-code
  url: https://artifacts.apis.io/qrcodly-de/skills/qrcodly-de-create-and-retrieve-qr-code.md
- name: qrcodly-de-create-and-retrieve-short-url
  slug: qrcodly-de-create-and-retrieve-short-url
  url: https://artifacts.apis.io/qrcodly-de/skills/qrcodly-de-create-and-retrieve-short-url.md
- name: qrcodly-de-create-template
  slug: qrcodly-de-create-template
  url: https://artifacts.apis.io/qrcodly-de/skills/qrcodly-de-create-template.md
- name: qrcodly-de-qr-code-share
  slug: qrcodly-de-qr-code-share
  url: https://artifacts.apis.io/qrcodly-de/skills/qrcodly-de-qr-code-share.md
slug: qrcodly-de
tags:
- QR Codes
- URL Shorteners
- Analytics
- Open Source
website: https://qrcodly.de/
---
