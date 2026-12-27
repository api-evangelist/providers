---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
api_count: 0
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.zaria.xyz/
- group: auth
  href: https://artifacts.apis.io/zaria/security/zaria-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zaria-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zaria/security/zaria-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/zaria-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zaria.xyz/
- group: design
  href: https://artifacts.apis.io/zaria/lifecycle/zaria-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zaria-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/zaria/well-known/zaria-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zaria-security.txt
- group: agent
  href: https://artifacts.apis.io/zaria/well-known/zaria-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zaria-well-known.yml
- group: other
  href: https://artifacts.apis.io/zaria/hosts/zaria-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zaria-hosts.yml
- group: other
  href: https://artifacts.apis.io/zaria/vendors/zaria-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zaria-vendors.yml
- group: auth
  href: https://artifacts.apis.io/zaria/security/zaria-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zaria-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zaria/security/zaria-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zaria-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zaria.xyz/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zaria.xyz/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zaria.xyz/privacy
- group: operate
  title: ''
  type: Support
  url: https://zaria.xyz/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zariasystems/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://zaria.xyz/privacy
coverage:
  checked: '2026-12-24'
  detail: Zaria's site (zaria.xyz) sells loan servicing, collateral agency and advisory through demo requests only, its customer platform admin.zaria.xyz answers 403 to an outside GET, and no docs host, API reference or contract exists on zaria.xyz, api.zaria.xyz, status.zaria.xyz or trust.zaria.xyz.
  evidence:
  - status: 200
    url: https://zaria.xyz/
  - status: 200
    url: https://zaria.xyz/services/backup-servicing
  - status: 403
    url: https://admin.zaria.xyz/
  - status: 200
    url: https://status.zaria.xyz/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Zaria provides a real‑time infrastructure layer for loan servicing and collateral management, handling day‑to‑day loan payments, borrower administration, and automated liquidations across securities, digital assets, invoices and other financial assets. It offers primary and backup servicing, agency services such as collateral validation and payment processing, and advisory services for specialty lending programs, targeting lenders and capital‑market participants.
image: https://zaria.xyz/assets/illustrations/zaria-preview.png
layout: provider
modified: '2026-12-24'
name: Zaria
nav: Providers
network: true
overview: 'Zaria is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Loan Servicing, Collateral Management, Agency Services, Digital Assets, and asset based lending.


  Zaria''s developer surface includes support and 16 more developer resources.'
plans:
- name: Zaria Plans Pricing
  plan_count: 0
  slug: zaria-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 14.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.08
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 23.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zaria Domain Security
  slug: zaria-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zaria Vulnerability Disclosure
  slug: zaria-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Zaria Trust Center
  slug: zaria-trust-center
  summary_line: SOC 2 Type II
slug: zaria
tags:
- Loan Servicing
- Collateral Management
- Agency Services
- Digital Assets
- asset based lending
- Capital Markets
website: https://zaria.xyz/
---
