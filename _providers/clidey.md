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
api_count: 0
artifact_total: 1
common:
- group: docs
  title: ''
  type: Documentation
  url: https://blog.clidey.com/tag/guides/
- group: other
  href: https://artifacts.apis.io/clidey/hosts/clidey-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clidey-hosts.yml
- group: other
  href: https://artifacts.apis.io/clidey/vendors/clidey-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clidey-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://clidey.com/security
- group: company
  title: ''
  type: Blog
  url: https://blog.clidey.com/
- group: auth
  href: https://artifacts.apis.io/clidey/security/clidey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clidey-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clidey.com
- group: commercial
  title: ''
  type: Pricing
  url: https://clidey.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clidey.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clidey.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: http://status.clidey.com/
coverage:
  checked: '2026-12-14'
  detail: Provider's public docs lack a machine‑readable OpenAPI spec belonging to Clidey; available specs reference external example.com servers.
  evidence:
  - status: 200
    url: https://raw.githubusercontent.com/clidey/dory/main/docs/api-reference/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Clidey provides an enterprise resource planning (ERP) platform that unifies finance, inventory, sales, and people management into a single, customizable system. Built on top of existing data warehouses and cloud applications, Clidey enables businesses to run core operations without replacing their current tools. The platform offers modular suites covering general ledger, payroll, supply chain, and more, with a low-code assistant named Habibi for natural‑language queries. Public documentation, pricing details, and support resources are available through its website, and the company is backed by Y‑Combinator.
image: https://clidey.com/social/clidey-erp-3d-v3.png
layout: provider
modified: '2026-12-14'
name: Clidey
nav: Providers
network: true
overview: 'Clidey is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, ERP, Enterprise, Software-as-a-Service, and Low-Code.


  Clidey''s developer surface includes documentation, engineering blog, pricing, and 8 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 15.1
      score: 17.1
      weight: 0.15
    base: 15.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.63
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 23.8
  previous_composite: 15.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Clidey Domain Security
  slug: clidey-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: clidey
tags:
- Company
- ERP
- Enterprise
- Software-as-a-Service
- Low-Code
website: https://clidey.com
---
