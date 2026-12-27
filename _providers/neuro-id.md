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
api_count: 1
apis:
- description: Neuro-ID provides identity verification and fraud detection APIs as part of Experian's product suite.
  name: Neuro-ID API
  slug: neuro-id-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/neuro-id/security/neuro-id-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/neuro-id-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/neuro-id/well-known/neuro-id-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/neuro-id-well-known.yml
- group: other
  href: https://artifacts.apis.io/neuro-id/hosts/neuro-id-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neuro-id-hosts.yml
- group: other
  href: https://artifacts.apis.io/neuro-id/vendors/neuro-id-vendors.yml
  title: ''
  type: Vendors
  url: vendors/neuro-id-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.experian.com/index.php/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developer.experian.com/index.php/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.experian.com/index.php/get-started
- group: auth
  href: https://artifacts.apis.io/neuro-id/security/neuro-id-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/neuro-id-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/neuro-id/security/neuro-id-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neuro-id-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.experian.com/business/products/neuroid
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.experian.com/
- group: operate
  title: ''
  type: Support
  url: https://www.experian.com/help
- group: operate
  title: ''
  type: StatusPage
  url: https://status.neuro-id.com/
coverage:
  checked: '2026-12-17'
  detail: Developer portal pages are JavaScript‑rendered and no machine‑readable OpenAPI spec is publicly available.
  evidence:
  - status: 200
    url: https://developer.experian.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-16'
description: Neuro-ID provides identity verification and fraud detection solutions leveraging biometric and behavioral analytics. The company offers APIs that enable developers to integrate real‑time identity checks, device fingerprinting, and risk scoring into applications across financial services, e‑commerce, and healthcare. By combining neural network models with traditional data sources, Neuro‑ID aims to reduce fraud, improve compliance, and streamline onboarding processes for enterprises worldwide.
image: https://www.experian.com/content/dam/marketing/na/social/experian-og-image.png
layout: provider
modified: '2026-12-16'
name: Neuro-ID
nav: Providers
network: true
overview: 'Neuro-ID is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Identity Verification, Fraud Prevention, Biometric Analytics, and Risk Scoring.


  Neuro-ID''s developer surface includes getting-started guide, support, and 11 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.97
      facet: regulatory
      mean: 15.1
      score: 28.2
      weight: 0.15
    base: 17.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.29
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Neuro-ID Domain Security
  slug: neuro-id-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Neuro-ID Vulnerability Disclosure
  slug: neuro-id-vulnerability-disclosure
  summary_line: Hackerone
slug: neuro-id
tags:
- Company
- Identity Verification
- Fraud Prevention
- Biometric Analytics
- Risk Scoring
website: https://www.experian.com/business/products/neuroid
---
