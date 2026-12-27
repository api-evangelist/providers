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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Email MCP server API providing JMAP-based email operations for AI agents, hosted in the EU.
  name: Lettio Email MCP API
  slug: lettio-email-mcp-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/lettio-eu/plans/lettio-eu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lettio-eu-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lettio-eu/conformance/lettio-eu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lettio-eu-conformance.yml
- group: other
  href: https://artifacts.apis.io/lettio-eu/hosts/lettio-eu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lettio-eu-hosts.yml
- group: other
  href: https://artifacts.apis.io/lettio-eu/vendors/lettio-eu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lettio-eu-vendors.yml
- group: build
  href: https://artifacts.apis.io/lettio-eu/packages/lettio-eu-packages.yml
  title: ''
  type: SDKs
  url: packages/lettio-eu-packages.yml
- group: build
  href: https://artifacts.apis.io/lettio-eu/packages/lettio-eu-packages.yml
  title: ''
  type: Packages
  url: packages/lettio-eu-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lettio.eu/terms/
- group: auth
  title: ''
  type: Security
  url: https://lettio.eu/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lettio.eu/privacy/
- group: auth
  href: https://artifacts.apis.io/lettio-eu/security/lettio-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lettio-eu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lettio.eu/
- group: docs
  title: ''
  type: Documentation
  url: https://lettio.eu/developers/
- group: commercial
  title: ''
  type: Pricing
  url: https://lettio.eu/pricing/
- group: company
  title: ''
  type: Blog
  url: https://lettio.eu/blog/
- group: operate
  title: ''
  type: Roadmap
  url: https://lettio.eu/roadmap/
coverage:
  checked: '2026-11-15'
  detail: Developer documentation is HTML without any OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files.
  evidence:
  - status: 200
    url: https://lettio.eu/developers/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: Lettio provides private European email services with intelligent AI assistants. It offers open standards like IMAP, SMTP, JMAP, and CalDAV, hosted in the EU with GDPR‑ready backups, 2FA, and no data mining. The service is in closed beta, targeting privacy‑focused users and developers.
image: https://lettio.eu/og-image.png
layout: provider
modified: '2026-11-15'
name: Lettio
nav: Providers
network: true
overview: 'Lettio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Email, Privacy, Artificial Intelligence, European, and Open Standard.


  Lettio''s developer surface includes documentation, pricing, engineering blog, and 12 more developer resources.'
plans:
- name: Lettio Plans Pricing
  plan_count: 8
  slug: lettio-eu-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 24.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.09
  coverage:
    artifact_dirs: 13
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.1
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
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lettio-eu/lettio-eu-2026-12-08T224451.png
security:
- kind: domain-security
  name: Lettio Domain Security
  slug: lettio-eu-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lettio-eu
tags:
- Email
- Privacy
- Artificial Intelligence
- European
- Open Standard
website: https://lettio.eu/
---
