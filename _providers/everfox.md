---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/everfox/authentication/everfox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/everfox-authentication.yml
- group: design
  href: https://artifacts.apis.io/everfox/errors/everfox-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/everfox-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/everfox/llms/everfox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/everfox-llms.txt
- group: other
  href: https://artifacts.apis.io/everfox/hosts/everfox-hosts.yml
  title: ''
  type: Hosts
  url: hosts/everfox-hosts.yml
- group: other
  href: https://artifacts.apis.io/everfox/vendors/everfox-vendors.yml
  title: ''
  type: Vendors
  url: vendors/everfox-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.everfox.com/about/leadership/
- group: auth
  href: https://artifacts.apis.io/everfox/security/everfox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/everfox-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.everfox.com
- group: company
  title: ''
  type: Blog
  url: https://www.everfox.com/newsroom/
- group: operate
  title: ''
  type: Support
  url: https://www.everfox.com/customer-support/
- group: start
  title: ''
  type: SignUp
  url: https://www.everfox.com/contact/request-a-demo/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.everfox.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.everfox.com/legal/
- group: other
  href: https://artifacts.apis.io/everfox/privacy/everfox-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/everfox-privacy-policy.yml
coverage:
  checked: '2026-11-07'
  detail: API endpoints require authentication and return 403 for unauthenticated requests (e.g., https://info.everfox.com/mcp).
  evidence:
  - status: 403
    url: https://info.everfox.com/mcp
  reason: auth-required
  state: gated
created: '2026-11-07'
description: Everfox provides advanced cybersecurity solutions that secure data movement, user access, and threat protection for demanding environments. Their offerings include trusted information sharing, AI‑ready data pipelines, tactical data sharing, cloud‑ready unified access, secure partner collaboration, and insider risk detection, serving U.S. and global government, defense, and regulated industries.
image: https://www.everfox.com/favicon.ico
layout: provider
modified: '2026-11-07'
name: Everfox
nav: Providers
network: true
overview: 'Everfox is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Data, Cloud, and Government.


  Everfox''s developer surface includes authentication, engineering blog, support, signup flow, and 10 more developer resources.'
plans:
- name: Everfox Plans Pricing
  plan_count: 0
  slug: everfox-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.61
      facet: regulatory
      mean: 13.3
      score: 17.4
      weight: 0.15
    base: 15.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.43
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Everfox Authentication
  slug: everfox-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Everfox Domain Security
  slug: everfox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: everfox
tags:
- Company
- Security
- Data
- Cloud
- Government
website: https://www.everfox.com
---
