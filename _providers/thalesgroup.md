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
    agent_skills: verified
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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.thalesgroup.com/en/rss.xml
- group: other
  href: https://artifacts.apis.io/thalesgroup/vendors/thalesgroup-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thalesgroup-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.thalesgroup.com/en/global/group/psirt
- group: auth
  href: https://artifacts.apis.io/thalesgroup/well-known/thalesgroup-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/thalesgroup-security.txt
- group: agent
  href: https://artifacts.apis.io/thalesgroup/well-known/thalesgroup-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thalesgroup-well-known.yml
- group: other
  href: https://artifacts.apis.io/thalesgroup/hosts/thalesgroup-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thalesgroup-hosts.yml
- group: build
  href: https://artifacts.apis.io/thalesgroup/packages/thalesgroup-packages.yml
  title: ''
  type: SDKs
  url: packages/thalesgroup-packages.yml
- group: build
  href: https://artifacts.apis.io/thalesgroup/packages/thalesgroup-packages.yml
  title: ''
  type: Packages
  url: packages/thalesgroup-packages.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.thalesgroup.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ThalesGroup
- group: auth
  href: https://artifacts.apis.io/thalesgroup/security/thalesgroup-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/thalesgroup-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/thalesgroup/security/thalesgroup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thalesgroup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.thalesgroup.com
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/thalesgroup/fred
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/thalesgroup/agilab
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/thalesgroup/sql-data-guard
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/thalesgroup/data2report
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.thalesgroup.com
  reason: no-developer-program
  state: none
created: '2026-10-03'
description: Thales is a global technology leader providing advanced solutions for aerospace, defense, security, and digital identity. The company designs and integrates cutting‑edge systems ranging from secure communications and cyber‑defense to critical infrastructure protection and digital transformation services. With a presence in over 50 countries, Thales serves governments, enterprises, and individuals, delivering trusted technologies that safeguard data, assets, and people across complex environments.
layout: provider
modified: '2026-10-06'
name: Thales
nav: Providers
network: true
overview: 'Thales is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Aerospace, Defense, and Digital Identity.


  Thales'' developer surface includes documentation and 16 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 7.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.64
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 44.6
    operational_transparency: 4.8
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/thalesgroup/thalesgroup-2026-10-11T130827.png
security:
- kind: domain-security
  name: Thales Domain Security
  slug: thalesgroup-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Thales Vulnerability Disclosure
  slug: thalesgroup-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: thalesgroup
tags:
- Company
- Technology
- Aerospace
- Defense
- Digital Identity
website: https://www.thalesgroup.com
---
