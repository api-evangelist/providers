---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.4
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Percy Agentic Access
  operation_count: 13
  slug: percy-agentic-access
  summary_line: 13 operations · 7 acting
api_count: 1
apis:
- baseURL: https://percy.io/api/v1
  baseurl_source: declared
  description: A build logically groups the test sessions and snapshots of a run.
  name: Percy Builds API
  slug: percy-builds-api
- baseURL: https://percy.io/api/v1
  baseurl_source: declared
  description: A project logically groups builds on Percy.
  name: Percy Projects API
  slug: percy-projects-api
- baseURL: https://percy.io/api/v1
  baseurl_source: declared
  description: Snapshots are the individual visual comparisons within a build.
  name: Percy Snapshots API
  slug: percy-snapshots-api
- baseURL: https://percy.io/api/v1
  baseurl_source: declared
  description: Branchline sync and merge of approved snapshots across branch lines.
  name: Percy Visual Git API
  slug: percy-visual-git-api
artifact_total: 16
collections:
- collection_type: open
  name: Percy REST Builds API
  slug: open-percy-builds-api
- collection_type: open
  name: Percy REST Builds Projects API
  slug: open-percy-projects-api
- collection_type: open
  name: Percy REST Builds Snapshots API
  slug: open-percy-snapshots-api
- collection_type: open
  name: Percy REST Builds Visual Git API
  slug: open-percy-visual-git-api
- collection_type: open
  name: Percy REST API
  slug: open-percy
common:
- group: auth
  href: https://artifacts.apis.io/percy/security/percy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/percy-domain-security.yml
- group: other
  href: https://artifacts.apis.io/percy/capabilities/percy-capability-edges.yml
  title: Percy Business Capability Map
  type: CapabilityMap
  url: capabilities/percy-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/percy/agentic-access/percy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/percy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/percy/authentication/percy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/percy-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/percy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/browserstack
- group: company
  title: ''
  type: Website
  url: https://percy.io
- group: docs
  title: ''
  type: Documentation
  url: https://www.browserstack.com/docs/percy
- group: commercial
  href: https://artifacts.apis.io/percy/plans/percy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/percy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/percy/rate-limits/percy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/percy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/percy/finops/percy-finops.yml
  title: ''
  type: FinOps
  url: finops/percy-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://percy.io/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/percy/percy-visual-testing-agent
created: '2026-07-11'
description: Percy is an all-in-one visual testing and review platform, now part of BrowserStack. Test frameworks and CI upload DOM snapshots via the Percy CLI/SDK; Percy renders them across browsers and widths, diffs each against an approved baseline, and surfaces pixel-level visual changes for review and approval. On top of that workflow Percy exposes a documented REST API under https://percy.io/api/v1 for reading and managing Projects, Builds, and Snapshots, plus Visual Git (branchline) sync and merge operations. The snapshot capture/upload path itself is driven by the open-source Percy CLI and SDKs rather than a public REST upload endpoint.
finops:
- has_sources: true
  method: generated
  name: Percy Finops
  primary_unit: ''
  service_category: Software Testing and Quality
  slug: percy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/percy.png
layout: provider
modified: '2026-07-11'
name: Percy
nav: Providers
network: true
overview: 'Percy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Builds API, Projects API, Snapshots API, and 1 more. Tagged areas include Visual Testing, Visual Regression, Screenshots, QA, and Testing.


  The Percy catalog on APIs.io includes 1 Spectral governance ruleset.


  Percy''s developer surface includes authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Percy Plans Pricing
  plan_count: 3
  slug: percy-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: Percy Rate Limits
  slug: percy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Percy API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: percy-rules
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.5
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.1
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 58.1
    developer_ergonomics: 37.7
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 30.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/percy/percy-2026-09-02T151040.png
security:
- kind: authentication
  name: Percy Authentication
  slug: percy-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Percy Domain Security
  slug: percy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: percy
tags:
- Visual Testing
- Visual Regression
- Screenshots
- QA
- Testing
- CI/CD
- BrowserStack
- Developer Tools
website: https://percy.io
---
