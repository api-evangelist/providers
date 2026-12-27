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
api_count: 1
apis:
- description: API for Manera Technologies platform, providing access to mesh applications and data.
  name: Manera Platform API
  slug: manera-platform-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/maneratech-com/plans/maneratech-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/maneratech-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://maneratech.com/trust
- group: agent
  href: https://artifacts.apis.io/maneratech-com/llms/maneratech-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maneratech-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/maneratech-com/well-known/maneratech-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/maneratech-com-security.txt
- group: agent
  href: https://artifacts.apis.io/maneratech-com/well-known/maneratech-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/maneratech-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/maneratech-com/hosts/maneratech-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maneratech-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/maneratech-com/vendors/maneratech-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/maneratech-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://maneratech.com/security
- group: operate
  title: ''
  type: Roadmap
  url: https://maneratech.com/roadmap
- group: company
  title: ''
  type: Newsroom
  url: https://maneratech.com/press
- group: start
  title: ''
  type: GettingStarted
  url: https://maneratech.com/kb/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://maneratech.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://maneratech.com/blog
- group: auth
  href: https://artifacts.apis.io/maneratech-com/security/maneratech-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/maneratech-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/maneratech-com/security/maneratech-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/maneratech-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/maneratech-com/security/maneratech-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maneratech-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maneratech.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://maneratech.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://maneratech.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://maneratech.com/privacy
created: '2026-11-17'
description: Manera Technologies provides a sovereign intelligence mesh platform that replaces multiple enterprise tools such as Bloomberg, CrowdStrike, Wiz, Westlaw, CoStar and Mergermarket. It offers composite flagship applications for cyber security, treasury, strategy, legal, real estate, and decision intelligence, all delivered as a single subscription with audit‑trail transparency. The platform includes a mesh tier at $999/mo and standalone products, targeting enterprises seeking integrated AI‑native solutions with cryptographic audit trails and compliance readiness.
image: https://maneratech.com/og-manera.png
layout: provider
modified: '2026-11-17'
name: Manera Technologies
nav: Providers
network: true
overview: 'Manera Technologies is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Mesh, Enterprise, and Software-as-a-Service.


  Manera Technologies'' developer surface includes getting-started guide, changelog, engineering blog, pricing, and 16 more developer resources.'
plans:
- name: Manera Technologies Plans Pricing
  plan_count: 1
  slug: maneratech-com-plans-pricing
random_paper: 12
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 25.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.7
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 76.8
    operational_transparency: 28.6
  previous_composite: 26.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/maneratech-com/maneratech-com-2026-12-08T225912.png
security:
- kind: domain-security
  name: Manera Technologies Domain Security
  slug: maneratech-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Manera Technologies Vulnerability Disclosure
  slug: maneratech-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Manera Technologies Trust Center
  slug: maneratech-com-trust-center
  summary_line: SOC 2, PCI DSS, GDPR
slug: maneratech-com
tags:
- Company
- Artificial Intelligence
- Mesh
- Enterprise
- Software-as-a-Service
- Security
website: https://maneratech.com/
---
