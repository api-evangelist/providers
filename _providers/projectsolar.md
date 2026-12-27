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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/projectsolar/llms/projectsolar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/projectsolar-llms.txt
- group: auth
  href: https://artifacts.apis.io/projectsolar/well-known/projectsolar-refer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/projectsolar-refer-security.txt
- group: agent
  href: https://artifacts.apis.io/projectsolar/well-known/projectsolar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/projectsolar-well-known.yml
- group: other
  href: https://artifacts.apis.io/projectsolar/hosts/projectsolar-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/projectsolar-hosts.yml
- group: other
  href: https://artifacts.apis.io/projectsolar/vendors/projectsolar-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/projectsolar-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://projectsolar.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://projectsolar.com/policies/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://projectsolar.com/blogs/solar/pricing
- group: start
  title: ''
  type: Login
  url: https://projectsolar.com/account/login
- group: auth
  href: https://artifacts.apis.io/projectsolar/security/projectsolar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/projectsolar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://projectsolar.com
coverage:
  checked: '2026-12-20'
  detail: API reference page returns 404, no machine-readable spec found
  evidence:
  - status: 404
    url: https://projectsolar.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Project Solar provides transparent, affordable solar solutions across the United States. Founded in 2020, the company aims to simplify solar adoption with DIY and full‑service options, offering instant online quotes, clear pricing, and a focus on customer trust. By eliminating hidden fees and aggressive sales tactics, Project Solar has saved customers over $46 million and serves homeowners in 33 states, emphasizing honesty, efficiency, and continuous improvement.
image: http://projectsolar.com/cdn/shop/files/project-solar-social-image.jpg?v=1639432679
layout: provider
modified: '2026-12-20'
name: Project Solar
nav: Providers
network: true
overview: 'Project Solar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Solar, Homeowners, Installations, Batteries, and Warranty.


  Project Solar''s developer surface includes pricing and 10 more developer resources.'
plans:
- name: Project Solar Plans Pricing
  plan_count: 0
  slug: projectsolar-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 15.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.1
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Project Solar Domain Security
  slug: projectsolar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: projectsolar
tags:
- Solar
- Homeowners
- Installations
- Batteries
- Warranty
- AI Quoting
website: https://projectsolar.com
---
