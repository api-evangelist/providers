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
artifact_total: 1
common:
- group: design
  href: https://artifacts.apis.io/gunio/conformance/gunio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gunio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gunio/llms/gunio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gunio-llms.txt
- group: other
  href: https://artifacts.apis.io/gunio/hosts/gunio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gunio-hosts.yml
- group: other
  href: https://artifacts.apis.io/gunio/vendors/gunio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gunio-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gun.io/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gun.io/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://gun.io/pricing-calculator/
- group: company
  title: ''
  type: Newsroom
  url: https://gun.io/press/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gundotio
- group: company
  title: ''
  type: Blog
  url: https://gun.io/blog/
- group: auth
  href: https://artifacts.apis.io/gunio/security/gunio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gunio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gun.io/
coverage:
  checked: '2026-12-03'
  detail: Public docs exist but no OpenAPI/AsyncAPI/GraphQL/WSDL contract was found; attempted GET https://api.gun.io/openapi.json failed.
  evidence:
  - status: error
    url: https://api.gun.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Gunio is a technology marketplace that connects freelance software engineers with companies seeking high‑stakes engineering talent. It offers a platform for vetted developers, governance tools, and streamlined hiring processes, enabling organizations to quickly source, vet, and engage top engineering talent for complex projects. The service emphasizes quality, automated governance, and a curated talent pool to reduce hiring friction and improve delivery outcomes.
image: https://gun.io/wp-content/uploads/2026/03/OG.jpg
layout: provider
modified: '2026-12-02'
name: Gun.io
nav: Providers
network: true
overview: 'Gun.io is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software, Freelance, Marketplace, and Engineering.


  Gun.io''s developer surface includes pricing, engineering blog, and 10 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 14.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.78
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.8
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gunio/gunio-2026-12-08T213606.png
security:
- kind: domain-security
  name: Gun.io Domain Security
  slug: gunio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gunio
tags:
- Company
- Software
- Freelance
- Marketplace
- Engineering
website: https://gun.io/
---
