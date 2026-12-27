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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pricehubble.com/
- group: agent
  href: https://artifacts.apis.io/pricehubble/well-known/pricehubble-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pricehubble-well-known.yml
- group: other
  href: https://artifacts.apis.io/pricehubble/hosts/pricehubble-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pricehubble-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pricehubble.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.pricehubble.com/media
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.pricehubble.com/changelog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pricehubble
- group: auth
  href: https://artifacts.apis.io/pricehubble/security/pricehubble-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pricehubble-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pricehubble.com/
- group: company
  title: ''
  type: Blog
  url: https://www.pricehubble.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pricehubble.com/privacy/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pricehubble.com/privacy/terms-use
- group: operate
  title: ''
  type: Support
  url: https://www.pricehubble.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pricehubble-ag/
coverage:
  checked: '2026-12-20'
  detail: No OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL spec found on the provider's site.
  evidence:
  - status: 404
    url: https://www.pricehubble.com/openapi.json
  - status: 404
    url: https://www.pricehubble.com/api/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-19'
description: Pricehubble is a European B2B company that provides AI‑powered property intelligence solutions for financial institutions, real‑estate professionals, and insurers. Leveraging big data, advanced analytics and visualisation, its platform delivers property valuations, market insights, risk assessments and forecasting tools to help customers make data‑driven investment and lending decisions.
image: https://framerusercontent.com/assets/26eKlSEihQAEUX7Q9xVAsyABjl8.jpg
layout: provider
modified: '2026-12-19'
name: Pricehubble
nav: Providers
network: true
overview: 'Pricehubble is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Fintech, Artificial Intelligence, and Data Analytics.


  Pricehubble''s developer surface includes documentation, changelog, engineering blog, support, and 10 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 15.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.0
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pricehubble Domain Security
  slug: pricehubble-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pricehubble
tags:
- Company
- Real Estate
- Fintech
- Artificial Intelligence
- Data Analytics
website: https://www.pricehubble.com/
---
