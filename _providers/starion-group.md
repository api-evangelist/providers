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
    agent_skills: verified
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
  score: 21.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/starion-group/well-known/starion-group-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/starion-group-well-known.yml
- group: other
  href: https://artifacts.apis.io/starion-group/hosts/starion-group-hosts.yml
  title: ''
  type: Hosts
  url: hosts/starion-group-hosts.yml
- group: build
  href: https://artifacts.apis.io/starion-group/packages/starion-group-packages.yml
  title: ''
  type: SDKs
  url: packages/starion-group-packages.yml
- group: build
  href: https://artifacts.apis.io/starion-group/packages/starion-group-packages.yml
  title: ''
  type: Packages
  url: packages/starion-group-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stariongroup.eu/legal-notice/
- group: operate
  title: ''
  type: Support
  url: https://support.stariongroup.eu/support/home
- group: auth
  title: ''
  type: Security
  url: https://www.stariongroup.eu/category/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stariongroup.eu/privacy-notice/
- group: company
  title: ''
  type: Newsroom
  url: https://www.stariongroup.eu/news/
- group: company
  title: ''
  type: Blog
  url: https://www.stariongroup.eu/category/media-updates/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/STARIONGROUP
- group: auth
  href: https://artifacts.apis.io/starion-group/security/starion-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/starion-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.stariongroup.eu/
- group: other
  title: ''
  type: x-coverage
  url: https://api.stariongroup.eu/openapi.json
- group: commercial
  href: https://artifacts.apis.io/starion-group/terms/starion-group-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/starion-group-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/starion-group/privacy/starion-group-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/starion-group-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/starion-group/data-license/starion-group-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/starion-group-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/stariongroup/claude-kit
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/stariongroup/uml4net-sage
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://support.stariongroup.eu/mcp
  - status: 200
    url: https://www.stariongroup.eu/
  reason: no-developer-program
  state: none
created: '2026-10-26'
description: Starion Group provides system engineering services for space, defence, and critical infrastructures. Based in Europe, they offer expertise in satellite lifecycle, space systems engineering, security, ground segment operations, data engineering, MBSE, AI, and quantum technologies, serving both public and private sector clients.
image: https://www.stariongroup.eu/wp-content/uploads/2023/01/starion-logo.png
layout: provider
modified: '2026-10-26'
name: Starion Group
nav: Providers
network: true
overview: 'Starion Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Space, Defence, Engineering, and Critical Infrastructure.


  Starion Group''s developer surface includes support, engineering blog, and 17 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 16.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.28
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.2
    discoverability: 50.0
    operational_transparency: 14.3
  previous_composite: 17.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/starion-group/starion-group-2026-11-03T143739.png
security:
- kind: domain-security
  name: Starion Group Domain Security
  slug: starion-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: starion-group
tags:
- Company
- Space
- Defence
- Engineering
- Critical Infrastructure
website: https://www.stariongroup.eu/
---
