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
- description: Transect provides APIs for its environmental due‑diligence platform, documented at the Support site.
  name: Transect API
  slug: transect-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/transect/well-known/transect-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/transect-well-known.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.transect.com/
- group: other
  href: https://artifacts.apis.io/transect/hosts/transect-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/transect-hosts.yml
- group: other
  href: https://artifacts.apis.io/transect/vendors/transect-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/transect-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.transect.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.transect.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.transect.com/portal/static/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.transect.com/company/news/
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.transect.com/release-notes
- group: company
  title: ''
  type: Blog
  url: https://www.transect.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://support.transect.com/quick-start-guide-vision-pro
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/transect
- group: auth
  href: https://artifacts.apis.io/transect/security/transect-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/transect-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/transect/security/transect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transect-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.transect.com/
coverage:
  checked: '2026-12-23'
  detail: Support site provides documentation but no machine‑readable API spec was found.
  evidence:
  - status: 200
    url: https://support.transect.com/getting-started
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Transect provides an all‑in‑one environmental due‑diligence platform that helps customers assess site suitability for renewable energy, data centers, and other projects. The company offers tools for land acquisition, permitting, and regulatory compliance across the United States, serving industries such as solar, wind, energy storage, and utilities. Founded by Robin, a former field biologist, Transect combines field expertise with software to deliver comprehensive site‑selection insights.
image: https://www.transect.com/hubfs/Social%20Card%20-%202_1%20aspect%20ratio.png
layout: provider
modified: '2026-12-23'
name: Transect
nav: Providers
network: true
overview: 'Transect is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Environmental, Renewable Energy, Site Assessment, and Data Center.


  Transect''s developer surface includes support, changelog, engineering blog, getting-started guide, and 11 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 13.2
      score: 9.8
      weight: 0.15
    base: 18.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.69
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 58.9
    operational_transparency: 33.3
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
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Transect Domain Security
  slug: transect-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Transect Trust Center
  slug: transect-trust-center
  summary_line: SOC 2
slug: transect
tags:
- Company
- Environmental
- Renewable Energy
- Site Assessment
- Data Center
website: https://www.transect.com/
---
