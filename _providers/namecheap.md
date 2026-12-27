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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/namecheap/well-known/namecheap-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/namecheap-well-known.yml
- group: other
  href: https://artifacts.apis.io/namecheap/hosts/namecheap-hosts.yml
  title: ''
  type: Hosts
  url: hosts/namecheap-hosts.yml
- group: other
  href: https://artifacts.apis.io/namecheap/vendors/namecheap-vendors.yml
  title: ''
  type: Vendors
  url: vendors/namecheap-vendors.yml
- group: build
  href: https://artifacts.apis.io/namecheap/packages/namecheap-packages.yml
  title: ''
  type: SDKs
  url: packages/namecheap-packages.yml
- group: build
  href: https://artifacts.apis.io/namecheap/packages/namecheap-packages.yml
  title: ''
  type: Packages
  url: packages/namecheap-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/namecheap
- group: auth
  href: https://artifacts.apis.io/namecheap/security/namecheap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/namecheap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.namecheap.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.namecheap.com/help-center/
coverage:
  checked: '2026-12-16'
  detail: OpenAPI files not present at https://api.namecheap.com/openapi.json (404) and other common paths
  evidence:
  - status: 404
    url: https://api.namecheap.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Namecheap, Inc. is a domain registrar and web services provider offering domain name registration, web hosting, SSL certificates, email services, and a suite of online tools. Founded in 2000 and based in Phoenix, Arizona, Namecheap serves millions of customers worldwide, providing affordable domain management, security solutions, and hosting options for individuals and businesses.
layout: provider
modified: '2026-12-16'
name: Namecheap
nav: Providers
network: true
overview: 'Namecheap is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Domain Registrar, Web Hosting, SSL Certificates, Email Services, and Phoenix.


  Namecheap''s developer surface includes documentation and 8 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.51
      facet: regulatory
      mean: 18.4
      score: 8.3
      weight: 0.15
    base: 8.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.83
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 44.6
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.8
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Namecheap Domain Security
  slug: namecheap-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: namecheap
tags:
- Domain Registrar
- Web Hosting
- SSL Certificates
- Email Services
- Phoenix
website: https://www.namecheap.com
---
