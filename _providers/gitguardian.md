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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 27.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Scan files for secrets (API Keys, database credentials)
  name: GitGuardian
  slug: gitguardian
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/gitguardian/security/gitguardian-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gitguardian-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gitguardian/security/gitguardian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gitguardian-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://api.gitguardian.com/doc
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: company
  title: ''
  type: Blog
  url: https://blog.gitguardian.com/feed/
created: '2026-05-28'
description: Scan files for secrets (API Keys, database credentials)
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gitguardian.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.gitguardian.com over HTTP.
  name: GitGuardian MCP Server
  slug: gitguardian
modified: '2026-05-28'
name: GitGuardian
nav: Providers
network: true
overview: 'GitGuardian is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Security and Public APIs.


  GitGuardian''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 6.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.92
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 43.3
    operational_transparency: 9.5
  previous_composite: 5.9
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/gitguardian/gitguardian-2026-06-20T181849.png
security:
- kind: domain-security
  name: GitGuardian Domain Security
  slug: gitguardian-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: GitGuardian Vulnerability Disclosure
  slug: gitguardian-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: gitguardian
tags:
- Security
- Public APIs
website: https://api.gitguardian.com/doc
---
