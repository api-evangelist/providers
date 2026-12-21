---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-20'
api_count: 1
apis:
- description: API for BotPhone AI receptionist services
  name: BotPhone API
  slug: botphone-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/botphone-tel/plans/botphone-tel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/botphone-tel-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/botphone-tel/conventions/botphone-tel-conventions.yml
  title: ''
  type: Conventions
  url: conventions/botphone-tel-conventions.yml
- group: auth
  href: https://artifacts.apis.io/botphone-tel/authentication/botphone-tel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/botphone-tel-authentication.yml
- group: design
  href: https://artifacts.apis.io/botphone-tel/conformance/botphone-tel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/botphone-tel-conformance.yml
- group: agent
  href: https://artifacts.apis.io/botphone-tel/llms/botphone-tel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/botphone-tel-llms.txt
- group: agent
  href: https://artifacts.apis.io/botphone-tel/well-known/botphone-tel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/botphone-tel-well-known.yml
- group: other
  href: https://artifacts.apis.io/botphone-tel/hosts/botphone-tel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/botphone-tel-hosts.yml
- group: other
  href: https://artifacts.apis.io/botphone-tel/vendors/botphone-tel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/botphone-tel-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.botphone.tel/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.botphone.tel/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.botphone.tel/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://www.botphone.tel/guides
- group: auth
  href: https://artifacts.apis.io/botphone-tel/security/botphone-tel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/botphone-tel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://botphone.tel/
- group: commercial
  href: https://artifacts.apis.io/botphone-tel/terms/botphone-tel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/botphone-tel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/botphone-tel/privacy/botphone-tel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/botphone-tel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/botphone-tel/eligibility/botphone-tel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/botphone-tel-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/botphone-tel/data-license/botphone-tel-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/botphone-tel-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://www.botphone.tel/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-02'
description: BotPhone builds and manages AI receptionists that answer every call 24/7, screen spam, qualify leads, and book appointments for small and mid-sized businesses. Their service is fully managed and live in days, starting from $100 per month, providing an automated front‑line for customer interaction.
image: https://www.botphone.tel/images/botphone-opengraph.png
layout: provider
modified: '2026-11-02'
name: BotPhone
nav: Providers
network: true
overview: 'BotPhone is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Telephony, Receptionist, Software-as-a-Service, and Bot Phone.


  BotPhone''s developer surface includes authentication, pricing, documentation, and 15 more developer resources.'
plans:
- name: BotPhone Plans Pricing
  plan_count: 2
  slug: botphone-tel-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 23.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.35
  coverage:
    artifact_dirs: 17
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.2
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BotPhone Authentication
  slug: botphone-tel-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: BotPhone Domain Security
  slug: botphone-tel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: botphone-tel
tags:
- Artificial Intelligence
- Telephony
- Receptionist
- Software-as-a-Service
- Bot Phone
website: https://botphone.tel/
---
