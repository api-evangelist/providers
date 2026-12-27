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
- description: Developer portal providing integration routes and documentation for Mypinpad payment platform.
  name: Mypinpad API
  slug: mypinpad-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://mypinpad.com/responsible-disclosure
- group: design
  href: https://artifacts.apis.io/mypinpad/conformance/mypinpad-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mypinpad-conformance.yml
- group: auth
  href: https://artifacts.apis.io/mypinpad/well-known/mypinpad-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mypinpad-security.txt
- group: agent
  href: https://artifacts.apis.io/mypinpad/well-known/mypinpad-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mypinpad-well-known.yml
- group: other
  href: https://artifacts.apis.io/mypinpad/hosts/mypinpad-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mypinpad-hosts.yml
- group: other
  href: https://artifacts.apis.io/mypinpad/vendors/mypinpad-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mypinpad-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mypinpad.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mypinpad.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://mypinpad.com/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mypinpad.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://mypinpad.com/developers/getting-started
- group: auth
  href: https://artifacts.apis.io/mypinpad/security/mypinpad-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mypinpad-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mypinpad/security/mypinpad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mypinpad-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mypinpad.com
coverage:
  checked: '2026-12-16'
  detail: Developer portal pages are rendered via JavaScript and no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://mypinpad.com/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-16'
description: Mypinpad Ltd provides an independent SoftPOS and mobile payment acceptance platform, enabling merchants, banks, PSPs and fintechs to accept card payments directly on Android and iOS devices without additional hardware. The solution emphasizes independence from card schemes, offers SDKs for native Android, iPhone Tap‑to‑Pay and a Flutter wrapper, and includes compliance, security and certification features. Mypinpad serves global customers across e‑commerce, banking and acquiring sectors, delivering a fully hosted, MPoC‑ready payment stack.
image: https://mypinpad.com/og?title=Independent%20SoftPOS%20%26%20Mobile%20Payment%20Acceptance
layout: provider
modified: '2026-12-16'
name: Mypinpad
nav: Providers
network: true
overview: 'Mypinpad is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, SoftPOS, Authentication, White‑label apps, and Fintech.


  Mypinpad''s developer surface includes getting-started guide and 13 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 19.5
      score: 26.3
      weight: 0.15
    base: 15.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.8
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 20.9
    discoverability: 69.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mypinpad Domain Security
  slug: mypinpad-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mypinpad Vulnerability Disclosure
  slug: mypinpad-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mypinpad
tags:
- Payments
- SoftPOS
- Authentication
- White‑label apps
- Fintech
- Mobile Payments
- PCI MPoC
website: https://mypinpad.com
---
