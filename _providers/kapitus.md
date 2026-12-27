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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/kapitus/llms/kapitus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kapitus-llms.txt
- group: agent
  href: https://artifacts.apis.io/kapitus/well-known/kapitus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kapitus-well-known.yml
- group: other
  href: https://artifacts.apis.io/kapitus/hosts/kapitus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kapitus-hosts.yml
- group: other
  href: https://artifacts.apis.io/kapitus/vendors/kapitus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kapitus-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://kapitus.com/blog
- group: auth
  href: https://artifacts.apis.io/kapitus/security/kapitus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kapitus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kapitus.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.kapitus.com/
- group: docs
  title: ''
  type: Documentation
  url: https://kapitus.com/developer-documentation
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kapitus.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kapitus.com/terms-of-use
coverage:
  checked: '2026-12-14'
  detail: Main website renders docs via JavaScript, no machine‑readable OpenAPI spec found.
  evidence:
  - status: 404
    url: https://kapitus.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Kapitus provides flexible financing solutions for small businesses, offering term loans and lines of credit ranging from $5,000 to $5 million. Their platform enables quick loan applications, multiple offers, and easy comparison to find the best fit for each business. Kapitus focuses on fast, transparent, and customizable funding options to help entrepreneurs grow and manage cash flow.
image: https://kapitus.com/wp-content/uploads/2026/08/schema-logo.png
layout: provider
modified: '2026-12-14'
name: Kapitus
nav: Providers
network: true
overview: 'Kapitus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Small Business, Loans, Credit, and Funding.


  Kapitus'' developer surface includes engineering blog, documentation, and 9 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 15.1
      score: 18.5
      weight: 0.15
    base: 13.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.63
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Kapitus Domain Security
  slug: kapitus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kapitus
tags:
- Finance
- Small Business
- Loans
- Credit
- Funding
website: https://kapitus.com
---
