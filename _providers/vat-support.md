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
    mcp_server: documented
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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public VAT rate lookup API as described on the provider's snapshot endpoint.
  name: VAT Support Snapshot API
  slug: vat-support-snapshot-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/vat-support/plans/vat-support-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vat-support-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/vat-support/llms/vat-support-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vat-support-llms.txt
- group: agent
  href: https://artifacts.apis.io/vat-support/mcp/vat-support-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vat-support-mcp.yml
- group: other
  href: https://artifacts.apis.io/vat-support/hosts/vat-support-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vat-support-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://vat.support/ru/register-ru/
- group: start
  title: ''
  type: GettingStarted
  url: https://vat.support/eori/
- group: auth
  href: https://artifacts.apis.io/vat-support/security/vat-support-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vat-support-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vat.support/
- group: commercial
  title: ''
  type: Pricing
  url: https://vat.support/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vat.support/privacy-policy/
- group: operate
  title: ''
  type: Contact
  url: https://vat.support/contact/
coverage:
  checked: '2026-11-28'
  detail: No OpenAPI/AsyncAPI/GraphQL spec found; snapshot.vat.support/openapi.json returns HTML page instead of a spec.
  evidence:
  - status: 200
    url: https://snapshot.vat.support/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: VAT Support Global provides end‑to‑end VAT registration, filing and compliance services across 30+ European jurisdictions. It helps ecommerce merchants, marketplaces and B2B sellers automate OSS/IOSS returns, manage fiscal representation, and stay compliant with EU VAT directives through a dedicated portal and expert tax advisors.
image: https://vat.support/wp-content/uploads/2026/04/cropped-VAT-Support-Company-Logo-1.png
layout: provider
mcp_servers:
- description: Remote MCP server at vat.support.
  name: VAT Support Global MCP Server
  slug: vat-support-mcp-yml
modified: '2026-11-27'
name: VAT Support Global
nav: Providers
network: true
overview: 'VAT Support Global is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include VAT, Compliance, Tax, E-Commerce, and EU.


  VAT Support Global''s developer surface includes signup flow, getting-started guide, pricing, and 8 more developer resources.'
plans:
- name: VAT Support Global Plans Pricing
  plan_count: 8
  slug: vat-support-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 20.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.25
  coverage:
    artifact_dirs: 10
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 0.0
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
  previous_composite: 19.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VAT Support Global Domain Security
  slug: vat-support-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: vat-support
tags:
- VAT
- Compliance
- Tax
- E-Commerce
- EU
website: https://vat.support/
---
