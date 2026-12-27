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
- description: Pathstream provides a developer portal with documentation for its professional development platform.
  name: Pathstream API
  slug: pathstream-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/pathstream/well-known/pathstream-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pathstream-help-security.txt
- group: agent
  href: https://artifacts.apis.io/pathstream/well-known/pathstream-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pathstream-well-known.yml
- group: other
  href: https://artifacts.apis.io/pathstream/hosts/pathstream-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pathstream-hosts.yml
- group: other
  href: https://artifacts.apis.io/pathstream/vendors/pathstream-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pathstream-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pathstream.com/terms-of-use-enterprise
- group: operate
  title: ''
  type: Support
  url: https://help.pathstream.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pathstream.com/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://pathstream.com/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://help.pathstream.com/
- group: auth
  href: https://artifacts.apis.io/pathstream/security/pathstream-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pathstream-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pathstream.com/
coverage:
  checked: '2026-12-18'
  detail: Documentation pages exist but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://pathstream.com/getting-started
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Pathstream provides professional development and training programs for frontline teams across industries such as banking, health insurance, logistics, and telecom. Partnering with top universities, Pathstream offers AI readiness curricula, skill-building courses, and pathways to earn college credit. Their platform helps employees develop durable skills and judgment needed for an AI‑driven workplace, delivering measurable business and human impact.
image: https://pathstream-website.transforms.svdcdn.com/production/Homepage/pathstream.webp?w=1200&h=630&auto=compress%2Cformat&fit=crop&dm=1795447329&s=a8c7a5d0adc5f941f03bde8853f849ce
layout: provider
modified: '2026-12-18'
name: Pathstream
nav: Providers
network: true
overview: 'Pathstream is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Professional Development, AI Readiness, Banking, Insurance, and Telecommunications.


  Pathstream''s developer surface includes support, getting-started guide, documentation, and 8 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.29
      facet: regulatory
      mean: 16.6
      score: 14.7
      weight: 0.15
    base: 16.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.26
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 25.6
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pathstream Domain Security
  slug: pathstream-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pathstream
tags:
- Professional Development
- AI Readiness
- Banking
- Insurance
- Telecommunications
website: https://pathstream.com/
---
