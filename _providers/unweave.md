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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: half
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
  score: 2.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/unweave/plans/unweave-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unweave-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/unweave/security/unweave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unweave-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.unweave.io/
- group: company
  title: ''
  type: Blog
  url: https://www.unweave.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.unweave.io/changelog
- group: operate
  href: https://artifacts.apis.io/unweave/changelog/unweave-changelog.yml
  title: Changelog artifact
  type: ChangeLog
  url: changelog/unweave-changelog.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.unweave.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.unweave.io/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.unweave.io/privacy
- group: operate
  title: Discord community
  type: Support
  url: https://discord.gg/ydyVHbFjPt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unweave
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/unweaveio
- group: docs
  title: Docs source (docs.unweave.io is offline)
  type: Documentation
  url: https://github.com/unweave/unweave-v1/tree/master/docs/src/pages/docs
- group: build
  href: https://artifacts.apis.io/unweave/cli/unweave-cli.yml
  title: ''
  type: CLI
  url: cli/unweave-cli.yml
- group: build
  href: https://artifacts.apis.io/unweave/packages/unweave-packages.yml
  title: ''
  type: Packages
  url: packages/unweave-packages.yml
- group: build
  href: https://artifacts.apis.io/unweave/packages/unweave-packages.yml
  title: Go client library (CLI client package)
  type: SDKs
  url: packages/unweave-packages.yml
- group: agent
  href: https://artifacts.apis.io/unweave/llms/unweave-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unweave-llms.txt
- group: commercial
  href: https://artifacts.apis.io/unweave/terms/unweave-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/unweave-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/unweave/privacy/unweave-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/unweave-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/unweave/eligibility/unweave-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/unweave-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/unweave/data-license/unweave-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/unweave-data-license.yml
created: '2026-07-17'
description: 'Unweave is a London-based developer platform that describes itself as "Supabase for Machine Learning" — open source machine learning development environments with serverless GPU sessions, persistent volumes, SSH/VS Code access, project linking, and bring-your-own-cloud provider support (e.g. LambdaLabs), driven by a first-party CLI. Backed by Speedinvest. The platform is open source (Go) on GitHub, but development has been dormant since mid-2023: the docs and API hosts are offline while the marketing site, blog, changelog, and pricing pages remain up.'
image: https://unweave.io/meta-image.png
layout: provider
modified: '2026-07-21'
name: Unweave
nav: Providers
network: true
overview: 'Unweave is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Machine Learning, GPU Compute, Developer Tools, MLOps, and Cloud Infrastructure.


  Unweave''s developer surface includes engineering blog, changelog, pricing, support, documentation, CLI, and 15 more developer resources.'
plans:
- name: Unweave Plans Pricing
  plan_count: 2
  slug: unweave-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 24.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.26
  coverage:
    artifact_dirs: 16
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 48.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 24.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/unweave/unweave-2026-09-02T165004.png
security:
- kind: domain-security
  name: Unweave Domain Security
  slug: unweave-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: unweave
tags:
- Machine Learning
- GPU Compute
- Developer Tools
- MLOps
- Cloud Infrastructure
- Serverless
- Developer Environments
- Artificial Intelligence
website: https://www.unweave.io/
---
