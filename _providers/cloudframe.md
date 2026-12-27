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
  href: https://artifacts.apis.io/cloudframe/hosts/cloudframe-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloudframe-hosts.yml
- group: build
  href: https://artifacts.apis.io/cloudframe/packages/cloudframe-packages.yml
  title: ''
  type: SDKs
  url: packages/cloudframe-packages.yml
- group: build
  href: https://artifacts.apis.io/cloudframe/packages/cloudframe-packages.yml
  title: ''
  type: Packages
  url: packages/cloudframe-packages.yml
- group: other
  title: ''
  type: Leadership
  url: https://CloudFrame.com/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cloudframe
- group: auth
  href: https://artifacts.apis.io/cloudframe/security/cloudframe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudframe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cloudframe.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.cloudframe.com
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-10-09'
description: CloudFrame provides mainframe modernization and COBOL transformation solutions, helping enterprises modernize legacy mainframe applications with confidence and velocity. Their platform offers tools like Continuum, CodeNavigator, and Atlas to analyze, transform, and migrate mainframe workloads to cloud-native environments, accelerating digital transformation and reducing operational risk.
image: https://CloudFrame.com/website/cf_og_image.png
layout: provider
modified: '2026-10-09'
name: CloudFrame
nav: Providers
network: true
overview: CloudFrame is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mainframe, Modernization, COBOL, and Cloud.
random_paper: 18
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 7.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.25
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 5.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CloudFrame Domain Security
  slug: cloudframe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cloudframe
tags:
- Company
- Mainframe
- Modernization
- COBOL
- Cloud
- Enterprise
website: https://www.cloudframe.com
---
