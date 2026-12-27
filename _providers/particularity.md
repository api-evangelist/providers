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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/particularity/security/particularity-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/particularity-trust-center.yml
- group: design
  href: https://artifacts.apis.io/particularity/lifecycle/particularity-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/particularity-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/particularity/hosts/particularity-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/particularity-hosts.yml
- group: other
  href: https://artifacts.apis.io/particularity/vendors/particularity-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/particularity-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.particularity.io/
- group: auth
  href: https://artifacts.apis.io/particularity/security/particularity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/particularity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://particularity.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://particularity.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://particularity.io/privacy
- group: company
  title: ''
  type: Blog
  url: https://particularity.substack.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Particularity-Inc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/particularity-inc/about/
coverage:
  checked: '2026-12-23'
  detail: Particularity sells a consumer-protection investigation platform directly to government regulators (demo by Calendly booking or email); its site links no docs, API reference or developer program, /docs and /llms.txt return 404, api.particularity.io and docs.particularity.io do not resolve, and its GitHub org has no public repos.
  evidence:
  - status: 200
    url: https://particularity.io
  - status: 404
    url: https://particularity.io/docs
  - status: 404
    url: https://particularity.io/llms.txt
  - status: 200
    url: https://trust.particularity.io/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Particularity, Inc. is a Delaware public benefit corporation building tools for consumer protection: a platform for government regulators that runs proactive checks of live websites for hidden checkout fees, hard-to-cancel subscriptions, fake urgency and missing renewal disclosures, saves screenshot evidence with an auditable record, triages complaints across data sources and links case evidence to legal elements. It is sold to agencies directly and publishes no public developer API.'
image: https://particularity.io/og.png?v=4
layout: provider
modified: '2026-12-23'
name: Particularity
nav: Providers
network: true
overview: 'Particularity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Protection, Government, RegTech, and Compliance.


  Particularity''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 13.3
      score: 16.5
      weight: 0.15
    base: 10.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.21
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 19.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Particularity Domain Security
  slug: particularity-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Particularity Trust Center
  slug: particularity-trust-center
  summary_line: trust center published
slug: particularity
tags:
- Company
- Consumer Protection
- Government
- RegTech
- Compliance
- Public Benefit Corporation
website: https://particularity.io
---
