---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    auth_clarity: false
    cli: quarter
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Facet provides an agentic commerce platform that enables AI agents to discover, browse, and purchase from online stores via the Sprylings app.
  name: Facet API
  slug: facet-api
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/facet-llc/cli/facet-llc-cli.yml
  title: ''
  type: CLI
  url: cli/facet-llc-cli.yml
- group: operate
  href: https://artifacts.apis.io/facet-llc/changelog/facet-llc-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/facet-llc-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://facet.llc/legal/security.html
- group: agent
  href: https://artifacts.apis.io/facet-llc/llms/facet-llc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/facet-llc-llms.txt
- group: auth
  href: https://artifacts.apis.io/facet-llc/well-known/facet-llc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/facet-llc-security.txt
- group: agent
  href: https://artifacts.apis.io/facet-llc/well-known/facet-llc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/facet-llc-well-known.yml
- group: other
  href: https://artifacts.apis.io/facet-llc/hosts/facet-llc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/facet-llc-hosts.yml
- group: other
  href: https://artifacts.apis.io/facet-llc/vendors/facet-llc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/facet-llc-vendors.yml
- group: build
  href: https://artifacts.apis.io/facet-llc/packages/facet-llc-packages.yml
  title: ''
  type: SDKs
  url: packages/facet-llc-packages.yml
- group: build
  href: https://artifacts.apis.io/facet-llc/packages/facet-llc-packages.yml
  title: ''
  type: Packages
  url: packages/facet-llc-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://facet.llc/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://facet.llc/legal/privacy.html
- group: company
  title: ''
  type: Newsroom
  url: https://facet.llc/press/boson-x402b.html
- group: auth
  href: https://artifacts.apis.io/facet-llc/security/facet-llc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/facet-llc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/facet-llc/security/facet-llc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/facet-llc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://facet.llc/
- group: commercial
  href: https://artifacts.apis.io/facet-llc/terms/facet-llc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/facet-llc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/facet-llc/privacy/facet-llc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/facet-llc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/facet-llc/eligibility/facet-llc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/facet-llc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/facet-llc/ai-preferences/facet-llc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/facet-llc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/facet-llc/data-license/facet-llc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/facet-llc-data-license.yml
coverage:
  checked: '2026-11-07'
  detail: Spec endpoints redirect to a login page (HTTP 307) requiring a token, indicating a sales gate.
  evidence:
  - status: 307
    url: https://app.facet.llc/openapi.json
  reason: sales-gate
  state: gated
created: '2026-11-07'
description: Facet provides an agentic commerce platform that enables AI agents to discover, browse, and purchase from online stores via the Sprylings app. It offers a second checkout flow where agents use a Facet KYA token to securely sign requests, with payments settled on-chain in USDC on Base or via Stripe. Merchants can list their catalog, set pricing, and receive signed receipts. The platform includes a business directory, pricing plans, and developer tools for integration, aiming to make commerce agent‑ready and secure.
image: https://facet.llc/favicon.ico
layout: provider
modified: '2026-11-07'
name: Facet
nav: Providers
network: true
overview: 'Facet is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Commerce, Payments, Artificial Intelligence, Agentic Commerce, and Marketplace.


  Facet''s developer surface includes CLI, changelog, and 19 more developer resources.'
plans:
- name: Facet Plans Pricing
  plan_count: 0
  slug: facet-llc-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Facet Rate Limits
  slug: facet-llc-rate-limits
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 19.5
      score: 17.8
      weight: 0.15
    base: 20.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.16
  coverage:
    artifact_dirs: 25
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 76.8
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.2
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Facet Authentication
  slug: facet-llc-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Facet Domain Security
  slug: facet-llc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Facet Vulnerability Disclosure
  slug: facet-llc-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: facet-llc
tags:
- Commerce
- Payments
- Artificial Intelligence
- Agentic Commerce
- Marketplace
website: https://facet.llc/
---
