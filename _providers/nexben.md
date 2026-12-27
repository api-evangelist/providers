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
api_count: 1
apis:
- description: Developer portal providing API reference and documentation for Nexben services.
  name: Nexben API
  slug: nexben-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/nexben/llms/nexben-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nexben-llms.txt
- group: other
  href: https://artifacts.apis.io/nexben/hosts/nexben-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nexben-hosts.yml
- group: other
  href: https://artifacts.apis.io/nexben/vendors/nexben-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nexben-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.nexben.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/nexben/security/nexben-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexben-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nexben.com/
- group: operate
  title: ''
  type: Support
  url: https://www.nexben.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.nexben.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nexben.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nexben.com/terms-and-conditions/
coverage:
  checked: '2026-12-17'
  detail: API endpoints return 403 Forbidden, indicating authentication is required.
  evidence:
  - status: 403
    url: https://api.nexben.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-12-16'
description: Nexben provides full‑service ICHRA administration and FMO services, helping benefit consultants, employers, employees, and carriers navigate complex health‑benefit landscapes. The company offers integrated platforms for individual health, Medicare, ancillary coverage, and group plans, delivering tools, compliance support, and personalized assistance to streamline benefits management.
image: http://www.nexben.com/wp-content/uploads/2026/07/nexben-preview-image-scaled.png
layout: provider
modified: '2026-12-16'
name: Nexben
nav: Providers
network: true
overview: 'Nexben is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include ICHRA, FMO, Benefit Administration, Medicare, and Individual Health.


  Nexben''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.75
      facet: regulatory
      mean: 12.1
      score: 7.1
      weight: 0.15
    base: 13.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.96
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nexben Domain Security
  slug: nexben-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nexben
tags:
- ICHRA
- FMO
- Benefit Administration
- Medicare
- Individual Health
- Ancillary
- Group
- Brokerage
website: https://www.nexben.com/
---
