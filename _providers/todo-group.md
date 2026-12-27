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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: 'Repolinter is an open source linting tool for repositories that validates compliance with open source best practices. It checks repositories for standard files like LICENSE, README, CONTRIBUTING, and '
  name: Repolinter
  slug: repolinter
- description: A GitHub Action that runs Repolinter on repositories as part of CI/CD workflows. Validates repositories against configurable rulesets to enforce open source compliance policies. Supports outputting re
  name: Repolinter Action
  slug: repolinter-action
- description: 'An interactive landscape mapping the Open Source Program Office ecosystem, including OSPO adopter organizations and tools supporting OSPO operations. Data is maintained in landscape.yml and browsable '
  name: OSPO Landscape
  slug: ospo-landscape
- description: A comprehensive collection of 23+ practitioner guides covering all aspects of running Open Source Program Offices. Topics include creating an OSPO, setting open source strategy, measuring program succ
  name: OSPO Guides
  slug: ospo-guides
- description: The OSPOlogy program provides monthly community webinars, working group meetings, and collaborative sessions focused on OSPO practices and challenges. It serves as the primary community engagement pla
  name: OSPOlogy
  slug: ospology
artifact_total: 29
common:
- group: commercial
  href: https://artifacts.apis.io/todo-group/plans/todo-group-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/todo-group-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/todo-group/rate-limits/todo-group-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/todo-group-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/todo-group/finops/todo-group-finops.yml
  title: ''
  type: FinOps
  url: finops/todo-group-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/todogroup/repolinter/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/todogroup/repolinter/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/todogroup/repolinter/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/todogroup/repolinter/blob/main/CODE-OF-CONDUCT
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/todogroup/repolinter/blob/main/CONTRIBUTING
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/todogroup/repolinter/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/todo-group/security/todo-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/todo-group-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/todo-group
- group: company
  title: ''
  type: Website
  url: https://todogroup.org/
- group: docs
  title: ''
  type: Documentation
  url: https://todogroup.org/guides/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/todogroup
- group: operate
  title: ''
  type: Slack
  url: https://slack.todogroup.org/
- group: company
  title: ''
  type: Newsletter
  url: https://todogroup.org/community/newsletter/
- group: design
  href: https://artifacts.apis.io/todo-group/rules/todo-group-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/todo-group-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/todo-group/vocabulary/todo-group-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/todo-group-vocabulary.yaml
- group: company
  title: ''
  type: Blog
  url: https://todogroup.org/blog/
- group: company
  title: ''
  type: Careers
  url: https://github.com/todogroup/ospo-career-path
- group: commercial
  href: https://artifacts.apis.io/todo-group/terms/todo-group-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/todo-group-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/todo-group/data-license/todo-group-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/todo-group-data-license.yml
created: '2026-03-16'
description: The TODO Group is an open community of practitioners under the Linux Foundation who collaborate on best practices, tools, and guidance for running successful Open Source Program Offices (OSPOs). It provides open source tooling including Repolinter for repository linting, the OSPO Landscape mapping OSPO adopters and tools, comprehensive OSPO guides and case studies, and OSPOlogy community programs. The TODO Group serves organizations managing enterprise open source strategies across 120+ member organizations.
features:
- description: Command-line tool for linting open source repositories against configurable compliance rulesets.
  name: Repolinter CLI
- description: Programmatic Node.js API for integrating repository linting into custom workflows and tools.
  name: Repolinter JavaScript API
- description: CI/CD integration for automated repository compliance checks in GitHub workflows.
  name: Repolinter GitHub Action
- description: Interactive ecosystem map of OSPO adopter organizations and supporting tools worldwide.
  name: OSPO Landscape
- description: Comprehensive practitioner guides covering all aspects of running an Open Source Program Office.
  name: OSPO Guides
- description: Monthly community webinars and working group sessions for OSPO practitioners.
  name: OSPOlogy Webinars
- description: Structured career framework defining roles, skills, and progression paths for OSPO professionals.
  name: OSPO Career Path
- description: Curated list of tools and resources for open source program management.
  name: Awesome OSPO
finops:
- has_sources: false
  method: generated
  name: TODO Group Finops
  primary_unit: request
  service_category: API
  slug: todo-group-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/todo-group.png
integrations:
- description: Repolinter Action integrates repository linting into GitHub CI/CD workflows.
  name: GitHub Actions
- description: TODO Group operates under the Linux Foundation governance and community infrastructure.
  name: Linux Foundation
- description: OSPO Landscape follows the CNCF landscape pattern for ecosystem visualization.
  name: CNCF Landscape
- description: Repolinter is distributed as an npm package and supports Node.js 12+ runtime.
  name: Node.js / npm
- description: Collaboration with Open Source Security Foundation on best practices for open source security and compliance.
  name: OpenSSF
layout: provider
modified: '2026-07-25'
name: TODO Group
nav: Providers
network: true
overview: 'TODO Group is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Community, Linux Foundation, Open Source, and OSPO.


  The TODO Group catalog on APIs.io includes 1 Spectral governance ruleset.


  TODO Group''s developer surface includes documentation, engineering blog, and 20 more developer resources.'
plans:
- name: TODO Group Plans Pricing
  plan_count: 3
  slug: todo-group-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: TODO Group Rate Limits
  slug: todo-group-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 29
  extends: []
  name: TODO Group API Rules
  rule_count: 29
  severity_counts:
    error: 8
    hint: 0
    info: 5
    warn: 16
  slug: todo-group-spectral-rules
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    - against: base
      contribution: 8.09
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 19.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.45
  coverage:
    artifact_dirs: 12
    catalog_earned: 45.0
    catalog_earned_first_party: 0.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 27.3
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 53.6
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 26.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/todo-group/todo-group-2026-06-20T195427.png
security:
- kind: domain-security
  name: TODO Group Domain Security
  slug: todo-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: todo-group
tags:
- Community
- Linux Foundation
- Open Source
- OSPO
use_cases:
- description: Use Repolinter and Repolinter Action to automate checks that all repos have required open source files and follow organizational policies.
  name: Repository Compliance Automation
- description: Use TODO Group guides and case studies to establish and launch a new Open Source Program Office within an organization.
  name: OSPO Program Launch
- description: Reference the OSPO Landscape to discover tools, peer organizations, and adopters in the OSPO ecosystem.
  name: OSPO Ecosystem Mapping
- description: Apply the OSPO Career Path framework to define roles and progression for open source professionals.
  name: Developer Career Development
- description: Leverage TODO Group best practice guides to define and implement an enterprise open source strategy.
  name: Open Source Strategy Development
- description: Participate in OSPOlogy webinars and TODO Group working groups to learn from and contribute to the OSPO community.
  name: Community Building
website: https://todogroup.org/
---
