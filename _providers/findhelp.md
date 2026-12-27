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
- description: API for accessing Findhelp's social care resource directory and referral system.
  name: Findhelp API
  slug: findhelp-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/findhelp/hosts/findhelp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/findhelp-hosts.yml
- group: other
  href: https://artifacts.apis.io/findhelp/vendors/findhelp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/findhelp-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.findhelp.org/signup?redirect_to=%2F
- group: auth
  href: https://artifacts.apis.io/findhelp/security/findhelp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/findhelp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.findhelp.org/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.findhelp.org/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.findhelp.org/legal/privacy
coverage:
  checked: '2026-12-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found on the documented developer site.
  evidence:
  - status: 200
    url: https://www.findhelp.org
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Findhelp is a social care platform that connects individuals with resources such as food, housing, health care, financial assistance, and more. The service offers a searchable directory of programs, a closed‑loop referral system for providers, analytics reporting, and payment processing tools. Founded in 2011, Findhelp operates a nationwide network of partners and aims to improve whole‑person health by simplifying access to social services across the United States.
image: https://findhelp.auntbertha.com/images/social/FH_minisplash_2026.jpg
layout: provider
modified: '2026-12-01'
name: Findhelp
nav: Providers
network: true
overview: 'Findhelp is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social Care, Health, Community, and Platform.


  Findhelp''s developer surface includes signup flow and 6 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 11.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.74
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Findhelp Domain Security
  slug: findhelp-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: findhelp
tags:
- Company
- Social Care
- Health
- Community
- Platform
website: https://www.findhelp.org/
---
