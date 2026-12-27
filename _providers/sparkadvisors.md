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
- description: API documentation is not publicly available; the provider offers a help center but no machine‑readable API specifications.
  name: Spark Platform API
  slug: spark-platform-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/sparkadvisors/well-known/sparkadvisors-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sparkadvisors-help-security.txt
- group: agent
  href: https://artifacts.apis.io/sparkadvisors/well-known/sparkadvisors-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sparkadvisors-well-known.yml
- group: other
  href: https://artifacts.apis.io/sparkadvisors/hosts/sparkadvisors-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sparkadvisors-hosts.yml
- group: other
  href: https://artifacts.apis.io/sparkadvisors/vendors/sparkadvisors-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sparkadvisors-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sparkadvisors.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.sparkadvisors.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sparkadvisors.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://platform.sparkadvisors.com/accounts/login/?next=/
- group: docs
  title: ''
  type: Documentation
  url: https://help.sparkadvisors.com/
- group: auth
  href: https://artifacts.apis.io/sparkadvisors/security/sparkadvisors-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sparkadvisors-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sparkadvisors.com
coverage:
  checked: '2026-12-22'
  detail: Help Center provides documentation but no public OpenAPI or other machine‑readable specifications.
  evidence:
  - status: 200
    url: https://help.sparkadvisors.com/en/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Spark Advisors is a Medicare brokerage and technology platform that provides agencies, field brokers, and call center operators with tools, data, and services to improve Medicare enrollment and compliance. The company offers resources such as benchmarks, training, and a resource hub, and supports customers through a help center, demos, and consulting services. It focuses on the independent Medicare network and aims to streamline operations for its partners.
image: https://cdn.prod.website-files.com/65aef3938b205fd47362e931/65afdec0fb253ba2795744d2_Group%202147207520.jpg
layout: provider
modified: '2026-12-22'
name: Spark Advisors
nav: Providers
network: true
overview: 'Spark Advisors is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Medicare, Brokerage, Technology, Healthcare, and Agency Services.


  Spark Advisors'' developer surface includes support, documentation, and 9 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 16.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.52
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 67.9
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Spark Advisors Domain Security
  slug: sparkadvisors-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sparkadvisors
tags:
- Medicare
- Brokerage
- Technology
- Healthcare
- Agency Services
- Company
website: https://www.sparkadvisors.com
---
