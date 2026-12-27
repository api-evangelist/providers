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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://www.ifco.com/responsible-disclosure/
- group: agent
  href: https://artifacts.apis.io/ifco/llms/ifco-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ifco-llms.txt
- group: auth
  href: https://artifacts.apis.io/ifco/well-known/ifco-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ifco-security.txt
- group: auth
  href: https://artifacts.apis.io/ifco/well-known/ifco-ifco-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ifco-ifco-security.txt
- group: agent
  href: https://artifacts.apis.io/ifco/well-known/ifco-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ifco-well-known.yml
- group: other
  href: https://artifacts.apis.io/ifco/hosts/ifco-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ifco-hosts.yml
- group: other
  href: https://artifacts.apis.io/ifco/vendors/ifco-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ifco-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ifco.com/legal-notice/
- group: auth
  href: https://artifacts.apis.io/ifco/security/ifco-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ifco-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ifco/security/ifco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ifco-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ifco.com
- group: company
  title: ''
  type: Blog
  url: https://www.ifco.com/blog/
- group: company
  title: ''
  type: AboutUs
  url: https://www.ifco.com/about-us/
- group: other
  title: ''
  type: Downloads
  url: https://www.ifco.com/downloads/
coverage:
  checked: '2026-12-14'
  detail: IFCO provides reusable packaging and does not expose a public API.
  evidence:
  - status: 200
    url: https://ifco.com
  reason: not-a-software-company
  state: none
created: '2026-12-13'
description: IFCO provides reusable packaging solutions for fresh groceries, offering a range of pallets, crates, and containers that improve sustainability and efficiency across the food supply chain. Their portfolio includes hybrid pallets, plastic pallets, floral buckets, and specialized packaging for fruits, vegetables, meat, fish, dairy, and baked goods. IFCO also delivers labeling guidelines, digital tools, and ESG initiatives to support traceability, waste reduction, and net‑zero goals for retailers and producers worldwide.
image: https://www.ifco.com/share.png
layout: provider
modified: '2026-12-13'
name: Ifco
nav: Providers
network: true
overview: 'Ifco is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Packaging, Sustainability, Food Supply Chain, and Reusable Containers.


  Ifco''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 10.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.38
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.4
  provenance:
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
security:
- kind: domain-security
  name: Ifco Domain Security
  slug: ifco-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ifco Vulnerability Disclosure
  slug: ifco-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ifco
tags:
- Company
- Packaging
- Sustainability
- Food Supply Chain
- Reusable Containers
website: https://www.ifco.com
---
