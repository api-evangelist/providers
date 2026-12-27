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
  band: agent-aware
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 13.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Ringback missed‑call text‑back service documentation
  name: Ringback
  slug: ringback
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/0xpi-com/mcp/0xpi-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/0xpi-com-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/0xpi-com/plans/0xpi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/0xpi-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/0xpi-com/llms/0xpi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/0xpi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/0xpi-com/well-known/0xpi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/0xpi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/0xpi-com/hosts/0xpi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/0xpi-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/0xpi-com/packages/0xpi-com-packages.yml
  title: ''
  type: SDKs
  url: packages/0xpi-com-packages.yml
- group: build
  href: https://artifacts.apis.io/0xpi-com/packages/0xpi-com-packages.yml
  title: ''
  type: Packages
  url: packages/0xpi-com-packages.yml
- group: docs
  title: ''
  type: Documentation
  url: https://ringback.0xpi.com/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://ringback.0xpi.com/help
- group: auth
  href: https://artifacts.apis.io/0xpi-com/security/0xpi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/0xpi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://0xpi.com/
- group: company
  title: ''
  type: Blog
  url: https://0xpi.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://0xpi.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://0xpi.com/legal
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/daleweaver1981
- group: other
  href: https://artifacts.apis.io/0xpi-com/privacy/0xpi-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/0xpi-com-privacy-policy.yml
coverage:
  checked: '2026-10-29'
  detail: Public documentation exists but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec is published.
  evidence:
  - status: 200
    url: https://ringback.0xpi.com/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: 0xpi is an independent software studio based in Seattle, Washington that builds AI‑powered tools for marketers, businesses, students, and buyers. Its product suite includes SDSentry for OSHA compliance, PantryPOS food‑pantry software, Ringback missed‑call text‑back, AdCreator AI for ads and SEO, AI Site Builder, Scholarize study tools, and Prime Reviews Pro. The company offers free trials and subscription pricing, with each product providing its own terms of service and privacy policy.
image: https://0xpi.com/0xpi.png
layout: provider
modified: '2026-10-29'
name: 0xpi-com
nav: Providers
network: true
overview: '0xpi-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Tools, SEO, Software, and Marketing.


  0xpi-com''s developer surface includes documentation, getting-started guide, engineering blog, and 13 more developer resources.'
plans:
- name: 0xpi-com Plans Pricing
  plan_count: 2
  slug: 0xpi-com-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: 0xpi-com Rate Limits
  slug: 0xpi-com-rate-limits
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 18.4
      score: 10.0
      weight: 0.15
    base: 20.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.73
  coverage:
    artifact_dirs: 15
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 66.7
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
  previous_composite: 19.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/0xpi-com/0xpi-com-2026-11-03T120057.png
security:
- kind: domain-security
  name: 0xpi-com Domain Security
  slug: 0xpi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 0xpi-com
tags:
- Artificial Intelligence
- Tools
- SEO
- Software
- Marketing
- Education
- Compliance
website: https://0xpi.com/
---
