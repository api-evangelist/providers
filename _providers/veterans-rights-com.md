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
  href: https://artifacts.apis.io/veterans-rights-com/llms/veterans-rights-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/veterans-rights-com-llms.txt
- group: other
  href: https://artifacts.apis.io/veterans-rights-com/hosts/veterans-rights-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/veterans-rights-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/veterans-rights-com/vendors/veterans-rights-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/veterans-rights-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/veterans-rights-com/security/veterans-rights-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veterans-rights-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://veterans-rights.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.veterans-rights.com/guide
- group: operate
  title: ''
  type: Support
  url: https://www.veterans-rights.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.veterans-rights.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.veterans-rights.com/terms
coverage:
  checked: '2026-11-28'
  detail: Home page is a JavaScript-rendered site with no machine-readable API documentation.
  evidence:
  - status: 200
    url: https://www.veterans-rights.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: Veterans’ Rights is an independent, public‑interest resource built by Growth Stack Technologies to help U.S. veterans navigate VA claim appeals, understand presumptive conditions, and find accredited assistance. The site offers free tools, decision reviews, rating calculators, and comprehensive guides without requiring accounts, aiming to empower veterans with clear, government‑sourced information.
image: https://www.veterans-rights.com/opengraph-image?e6b503544dd0ec75
layout: provider
modified: '2026-11-27'
name: Veterans’ Rights
nav: Providers
network: true
overview: 'Veterans’ Rights is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Veterans, Public Interest, Government Data, Legal Aid, and Non-Profit.


  Veterans’ Rights'' developer surface includes documentation, support, and 7 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.56
      facet: regulatory
      mean: 13.3
      score: 9.6
      weight: 0.15
    base: 11.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.19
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
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Veterans’ Rights Domain Security
  slug: veterans-rights-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: veterans-rights-com
tags:
- Veterans
- Public Interest
- Government Data
- Legal Aid
- Non-Profit
website: https://veterans-rights.com/
---
