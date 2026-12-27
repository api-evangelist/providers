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
    agent_skills: partial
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
    mcp_server: verified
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
  score: 10.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/valksor-com/mcp/valksor-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/valksor-com-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/valksor-com/hosts/valksor-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/valksor-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/valksor-com/vendors/valksor-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/valksor-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/valksor-com/packages/valksor-com-packages.yml
  title: ''
  type: SDKs
  url: packages/valksor-com-packages.yml
- group: build
  href: https://artifacts.apis.io/valksor-com/packages/valksor-com-packages.yml
  title: ''
  type: Packages
  url: packages/valksor-com-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/valksor
- group: auth
  href: https://artifacts.apis.io/valksor-com/security/valksor-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/valksor-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://valksor.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://valksor.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://valksor.com/terms
- group: operate
  title: ''
  type: Support
  url: https://valksor.com/contact
- group: start
  title: ''
  type: GettingStarted
  url: https://valksor.com/story
- group: docs
  title: ''
  type: Documentation
  url: https://valksor.com/services
- group: commercial
  href: https://artifacts.apis.io/valksor-com/terms/valksor-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/valksor-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/valksor-com/privacy/valksor-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/valksor-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/valksor-com/eligibility/valksor-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/valksor-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/valksor-com/data-license/valksor-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/valksor-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/valksor/margrave
coverage:
  checked: '2026-10-29'
  detail: The website renders via JavaScript and provides no machine‑readable API specification.
  evidence:
  - status: 404
    url: https://valksor.com/api-docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-29'
description: Valksor is a Latvian software development company that applies a clear Nordic approach to building robust back‑ends, clean architecture, and long‑lasting systems. The team focuses on custom development, SaaS platforms, and stabilising complex applications, emphasizing maintainability, performance, and transparency. Their philosophy rejects shortcuts and hype, favouring steady, practical engineering that serves businesses for years.
image: https://valksor.com/assets/www.valksor.com/infrastructure/images/logo.og-diYapmu.jpg
layout: provider
modified: '2026-10-29'
name: valksor-com
nav: Providers
network: true
overview: 'valksor-com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software Development, Custom Development, Software-as-a-Service, and Latvia.


  valksor-com''s developer surface includes support, getting-started guide, documentation, and 15 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 19.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.69
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 38.8
    discoverability: 51.7
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - latvia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/valksor-com/valksor-com-2026-11-03T145603.png
security:
- kind: domain-security
  name: valksor-com Domain Security
  slug: valksor-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: valksor-com
tags:
- Company
- Software Development
- Custom Development
- Software-as-a-Service
- Latvia
- Open Source
website: https://valksor.com/
---
