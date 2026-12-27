---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/anonyome-labs/plans/anonyome-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anonyome-labs-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/anonyome-labs/conformance/anonyome-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anonyome-labs-conformance.yml
- group: other
  href: https://artifacts.apis.io/anonyome-labs/hosts/anonyome-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anonyome-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/anonyome-labs/vendors/anonyome-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anonyome-labs-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://anonyome.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://anonyome.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://anonyome.com/pricing-plans-with-a-content-carousel/
- group: company
  title: ''
  type: Newsroom
  url: https://anonyome.com/home/media/
- group: other
  title: ''
  type: Leadership
  url: https://anonyome.com/team/jd-mumford/frame-1068-1/
- group: docs
  title: ''
  type: Documentation
  url: https://anonyome.com/resources/guides/
- group: company
  title: ''
  type: Blog
  url: https://anonyome.com/resources/blog/
- group: auth
  href: https://artifacts.apis.io/anonyome-labs/security/anonyome-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anonyome-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anonyome.com/
- group: other
  href: https://artifacts.apis.io/anonyome-labs/privacy/anonyome-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anonyome-labs-privacy-policy.yml
coverage:
  checked: 2026-09-25
  detail: The developer documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 0
    url: https://api.anonyome.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-24'
description: Anonyome Labs provides identity protection solutions through its MySudo suite, offering tools such as password management, VPN, and secure digital identity for individuals and businesses. The platform enables developers to integrate identity protection via APIs and SDKs, supporting privacy, secure communications, and verifiable credentials across multiple industries.
image: https://anonyome.com/wp-content/uploads/2024/04/woman-making-call-mysudo-1-jpg.webp
layout: provider
modified: '2026-09-24'
name: Anonyome Labs
nav: Providers
network: true
overview: 'Anonyome Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Identity, Privacy, and Security.


  Anonyome Labs'' developer surface includes pricing, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Anonyome Labs Plans Pricing
  plan_count: 19
  slug: anonyome-labs-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 19.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.23
  coverage:
    artifact_dirs: 13
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 42.9
    operational_transparency: 0.0
  previous_composite: 20.2
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/anonyome-labs/anonyome-labs-2026-10-11T094128.png
security:
- kind: domain-security
  name: Anonyome Labs Domain Security
  slug: anonyome-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: anonyome-labs
tags:
- Company
- Identity
- Privacy
- Security
website: https://anonyome.com/
---
