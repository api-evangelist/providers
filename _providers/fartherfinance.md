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
- group: agent
  href: https://artifacts.apis.io/fartherfinance/llms/fartherfinance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fartherfinance-llms.txt
- group: auth
  href: https://artifacts.apis.io/fartherfinance/well-known/fartherfinance-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fartherfinance-app-security.txt
- group: agent
  href: https://artifacts.apis.io/fartherfinance/well-known/fartherfinance-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fartherfinance-well-known.yml
- group: other
  href: https://artifacts.apis.io/fartherfinance/hosts/fartherfinance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fartherfinance-hosts.yml
- group: other
  href: https://artifacts.apis.io/fartherfinance/vendors/fartherfinance-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fartherfinance-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.farther.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.farther.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.farther.com/teams/olsen-little/blog
- group: docs
  title: ''
  type: Documentation
  url: https://doc.farther.com/
- group: auth
  href: https://artifacts.apis.io/fartherfinance/security/fartherfinance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fartherfinance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.farther.com
coverage:
  checked: '2026-12-01'
  detail: No public developer program or API documentation was found on the provider's sites.
  evidence:
  - status: 200
    url: https://doc.farther.com/
  reason: no-developer-program
  state: none
created: '2026-12-01'
description: Farther Finance provides intelligent wealth management services, offering integrated financial planning, investment management, tax optimization, and advisory solutions for individuals and institutions. The platform leverages technology to automate portfolio administration, deliver data-driven insights, and support advisors in delivering personalized wealth strategies. Farther Finance aims to unlock greater wealth throughout clients’ financial lives with a focus on transparency, security, and regulatory compliance.
image: https://www.farther.com/opengraph-image?f24bd5a7fce2dcec
layout: provider
modified: '2026-12-01'
name: Farther Finance
nav: Providers
network: true
overview: 'Farther Finance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Wealth Management, Investment, Advisory, and Technology.


  Farther Finance''s developer surface includes engineering blog, documentation, and 9 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 12.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.51
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Farther Finance Domain Security
  slug: fartherfinance-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fartherfinance
tags:
- Finance
- Wealth Management
- Investment
- Advisory
- Technology
website: https://www.farther.com
---
