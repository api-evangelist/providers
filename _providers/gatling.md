---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: bearer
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.3
  scored_at: '2026-12-20'
api_count: 2
apis:
- description: Gatling is an open source load and performance testing framework for web applications and APIs with a Scala-based DSL and detailed HTML reports.
  name: Gatling
  slug: gatling
- description: The Gatling Enterprise Edition public API enables you to trigger runs or fetch run results and metrics, including run metadata and performance percentile summaries.
  name: Gatling Enterprise Public API
  slug: gatling-enterprise
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/gatling/plans/gatling-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gatling-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gatling/rate-limits/gatling-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gatling-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gatling/finops/gatling-finops.yml
  title: ''
  type: FinOps
  url: finops/gatling-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://gatling.io/updates
- group: company
  title: ''
  type: BlogRSS
  url: https://gatling.io/updates/rss.xml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/gatling/gatling/issues
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/gatling/gatling/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/gatling/gatling/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/gatling/security/gatling-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gatling-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/gatling/security/gatling-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gatling-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gatling
- group: company
  title: ''
  type: Website
  url: https://gatling.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gatling.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gatling
- group: other
  title: ''
  type: Products
  url: https://gatling.io/products/
- group: build
  title: ''
  type: Integrations
  url: https://gatling.io/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.gatling.io/llms.txt
- group: other
  href: https://artifacts.apis.io/gatling/compliance/gatling-compliance.yml
  title: ''
  type: Attestations
  url: compliance/gatling-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gatling/gatling-ai-extensions
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://api.gatling.io/mcp
  - status: 403
    url: https://docs.gatling.io/mcp
  - status: 200
    url: https://gatling.io
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-03-25'
description: Gatling is an open source load and performance testing framework for web applications and APIs with a Scala-based DSL and detailed HTML reports. The Gatling Enterprise Edition exposes a public REST API for triggering runs and fetching run results and metrics.
finops:
- has_sources: false
  method: generated
  name: Gatling Finops
  primary_unit: request
  service_category: API
  slug: gatling-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gatling.png
layout: provider
modified: '2026-10-06'
name: Gatling
nav: Providers
network: true
overview: 'Gatling is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Load Testing, Performance Testing, and Testing.


  Gatling''s developer surface includes engineering blog, documentation, and 17 more developer resources.'
plans:
- name: Gatling Plans Pricing
  plan_count: 3
  slug: gatling-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: Gatling Rate Limits
  slug: gatling-rate-limits
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: base
      contribution: 3.36
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 16.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.51
  coverage:
    artifact_dirs: 11
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 29.5
    discoverability: 55.4
    operational_transparency: 11.9
  open_source:
    applies: true
    score: 50.0
  previous_composite: 19.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gatling/gatling-2026-06-20T181654.png
security:
- kind: domain-security
  name: Gatling Domain Security
  slug: gatling-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Gatling Trust Center
  slug: gatling-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
slug: gatling
tags:
- Load Testing
- Performance Testing
- Testing
website: https://gatling.io
---
