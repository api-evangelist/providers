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
- group: other
  href: https://artifacts.apis.io/malbek/hosts/malbek-hosts.yml
  title: ''
  type: Hosts
  url: hosts/malbek-hosts.yml
- group: other
  href: https://artifacts.apis.io/malbek/vendors/malbek-vendors.yml
  title: ''
  type: Vendors
  url: vendors/malbek-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.malbek.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.malbek.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.malbek.io/plans
- group: company
  title: ''
  type: Blog
  url: https://www.malbek.io/Blog
- group: auth
  href: https://artifacts.apis.io/malbek/security/malbek-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/malbek-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.malbek.io/
coverage:
  checked: '2026-12-15'
  detail: Malbek provides contract management software but offers no public developer API or documentation.
  evidence:
  - status: 200
    url: https://www.malbek.io/
  reason: no-developer-program
  state: none
created: '2026-12-15'
description: Malbek provides AI‑enhanced Contract Lifecycle Management (CLM) software that helps enterprises create, negotiate, approve, and manage contracts at scale. Its platform includes modules for contract authoring, workflow automation, risk analytics, and integrations with CRM and ERP systems, aiming to accelerate contracting velocity while ensuring compliance and governance.
image: https://www.malbek.io/wp-content/uploads/2023/12/Featured-image-2023-Malbek-Blog-Template-2-e1748382413778.png
layout: provider
modified: '2026-12-15'
name: Malbek
nav: Providers
network: true
overview: 'Malbek is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Contract Lifecycle Management, Artificial Intelligence, Commercial Intelligence, Clickwrap, and No‑code Integration.


  Malbek''s developer surface includes pricing, engineering blog, and 6 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 10.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.54
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Malbek Domain Security
  slug: malbek-domain-security
  summary_line: TLSv1.3 · DMARC
slug: malbek
tags:
- Contract Lifecycle Management
- Artificial Intelligence
- Commercial Intelligence
- Clickwrap
- No‑code Integration
- Enterprise Software
website: https://www.malbek.io/
---
