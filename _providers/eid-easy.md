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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/eid-easy/security/eid-easy-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/eid-easy-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/eid-easy/conformance/eid-easy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eid-easy-conformance.yml
- group: auth
  href: https://artifacts.apis.io/eid-easy/well-known/eid-easy-id-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eid-easy-id-security.txt
- group: agent
  href: https://artifacts.apis.io/eid-easy/well-known/eid-easy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eid-easy-well-known.yml
- group: other
  href: https://artifacts.apis.io/eid-easy/hosts/eid-easy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eid-easy-hosts.yml
- group: other
  href: https://artifacts.apis.io/eid-easy/vendors/eid-easy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eid-easy-vendors.yml
- group: build
  href: https://artifacts.apis.io/eid-easy/packages/eid-easy-packages.yml
  title: ''
  type: SDKs
  url: packages/eid-easy-packages.yml
- group: build
  href: https://artifacts.apis.io/eid-easy/packages/eid-easy-packages.yml
  title: ''
  type: Packages
  url: packages/eid-easy-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eideasy.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eideasy.com/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.eideasy.com/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.eideasy.com/tag/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://www.eideasy.com/es/blog/richer-eid-data-idv-aml-onboarding
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eideasy
- group: auth
  href: https://artifacts.apis.io/eid-easy/security/eid-easy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eid-easy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/eid-easy/security/eid-easy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eid-easy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eideasy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.eideasy.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.eideasy.com/guide
- group: commercial
  title: ''
  type: Pricing
  url: https://www.eideasy.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.eideasy.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.eideasy.com/contact
- group: operate
  title: ''
  type: StatusPage
  url: https://status.eideasy.com
- group: auth
  href: https://artifacts.apis.io/eid-easy/security/eid-easy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eid-easy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/eid-easy/security/eid-easy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eid-easy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eideasy.com/
- group: commercial
  href: https://artifacts.apis.io/eid-easy/terms/eid-easy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eid-easy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eid-easy/privacy/eid-easy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eid-easy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eid-easy/eligibility/eid-easy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eid-easy-eligibility.yml
coverage:
  checked: '2026-10-27'
  detail: Documentation at https://docs.eideasy.com/ is HTML without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://docs.eideasy.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-27'
description: eID Easy provides a cloud‑based platform for electronic signatures, e‑sealing and digital identity verification. Their API lets businesses integrate qualified electronic signatures, batch signing, one‑shot signatures, hash‑based signing, timestamping and seal creation into workflows. It also offers OAuth‑2.0 based identity‑as‑a‑service, supporting European Digital Identity Wallets and national eID systems via OpenID Connect. The service targets fintech, document management, healthcare, HR and compliance use‑cases, offering on‑premise seal options and SDKs for web and mobile integration.
image: https://cdn.prod.website-files.com/67ce33d5a79e102efad685c9/67ef9e8f7816421b03ee6ff7_eideasy_og_1.avif
layout: provider
modified: '2026-10-27'
name: eID Easy
nav: Providers
network: true
overview: 'eID Easy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Signature, E Sealing, eID, and Digital Identity.


  eID Easy''s developer surface includes getting-started guide, documentation, API reference, pricing, engineering blog, support, and 23 more developer resources.'
random_paper: 25
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 28.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.08
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 50.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.1
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eid-easy/eid-easy-2026-11-03T131327.png
security:
- kind: domain-security
  name: eID Easy Domain Security
  slug: eid-easy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: eID Easy Vulnerability Disclosure
  slug: eid-easy-vulnerability-disclosure
  summary_line: no policy recorded
slug: eid-easy
tags:
- Company
- E-Signature
- E Sealing
- eID
- Digital Identity
website: https://eideasy.com/
---
