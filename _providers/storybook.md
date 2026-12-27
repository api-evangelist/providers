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
    markdown_negotiation: true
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
  score: 4.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Storybook is an open-source frontend workshop for building UI components and pages in isolation. Supports React, Vue, Angular, Svelte, Web Components, Ember, Preact, and more. Core features include co
  name: Storybook
  slug: storybook
- description: 'The Storybook MCP (Model Context Protocol) server enables AI agents to interact with a running Storybook instance. Available as the @storybook/addon-mcp addon (runs within the dev server at /mcp) and '
  name: Storybook MCP Server
  slug: storybook-mcp
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/storybook/plans/storybook-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/storybook-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/storybook/rate-limits/storybook-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/storybook-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/storybook/finops/storybook-finops.yml
  title: ''
  type: FinOps
  url: finops/storybook-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/storybookjs/storybook/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/storybookjs/storybook/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/storybookjs/storybook/blob/next/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/storybookjs/storybook/blob/next/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/storybookjs/storybook/blob/next/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/storybookjs/storybook/blob/next/LICENSE
- group: auth
  href: https://artifacts.apis.io/storybook/security/storybook-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/storybook-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://storybook.js.org/
- group: docs
  title: ''
  type: Documentation
  url: https://storybook.js.org/docs
- group: company
  title: ''
  type: Blog
  url: https://storybook.js.org/blog
- group: learn
  title: ''
  type: Tutorials
  url: https://storybook.js.org/tutorials/
- group: build
  title: ''
  type: Integrations
  url: https://storybook.js.org/integrations/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://storybook.js.org/releases
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/storybookjs
- group: build
  title: ''
  type: NPM
  url: https://www.npmjs.com/package/storybook
- group: other
  title: ''
  type: X
  url: https://x.com/storybookjs
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/storybook
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@chromaticui
- group: commercial
  href: https://artifacts.apis.io/storybook/terms/storybook-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/storybook-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/storybook/data-license/storybook-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/storybook-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/storybookjs/skills
created: '2025-01-08'
description: Storybook is the industry-standard frontend workshop for building, documenting, and testing UI components in isolation. It supports React, Vue, Angular, Svelte, Web Components, and a dozen other frameworks. Developers write stories capturing component states, use addons for interaction testing, accessibility auditing, visual testing, and design integration, and publish component documentation for design systems and component libraries. Storybook 10+ includes an MCP server enabling AI agents to understand components, generate stories, and run tests. The project is open source (MIT) and maintained by the storybookjs GitHub organization.
examples:
- key_count: 3
  name: Storybook Button Story Example
  slug: storybook-button-story-example
- key_count: 5
  name: Storybook Mcp List Documentation Example
  slug: storybook-mcp-list-documentation-example
finops:
- has_sources: false
  method: generated
  name: Storybook Finops
  primary_unit: request
  service_category: API
  slug: storybook-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/storybook.png
json_schemas:
- name: Storybook Component Meta (CSF Default Export)
  property_count: 10
  slug: storybook-component-meta
- name: Storybook Story (CSF)
  property_count: 7
  slug: storybook-story
json_structures:
- name: Storybook Csf Structure
  property_count: 0
  slug: storybook-csf-structure
jsonld:
- class_count: 6
  name: Storybook Context
  property_count: 7
  slug: storybook-context
layout: provider
modified: '2026-05-02'
name: Storybook
nav: Providers
network: true
overview: 'Storybook is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Accessibility Testing, Component Documentation, Component Testing, Design Systems, and Front-End Development.


  The Storybook catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Storybook''s developer surface includes documentation, engineering blog, release notes, YouTube channel, and 20 more developer resources.'
plans:
- name: Storybook Plans Pricing
  plan_count: 3
  slug: storybook-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: Storybook Rate Limits
  slug: storybook-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Storybook — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: storybook-jsonschema-spectral-rules
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 15.1
      score: 14.6
      weight: 0.15
    - against: base
      contribution: 7.75
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 22.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.18
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.3
    catalog_earned_first_party: 0.0
    catalog_gap: 65.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 12.7
    developer_ergonomics: 22.6
    discoverability: 64.3
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 30.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/storybook/storybook-2026-06-20T194609.png
security:
- kind: domain-security
  name: Storybook Domain Security
  slug: storybook-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: storybook
tags:
- Accessibility Testing
- Component Documentation
- Component Testing
- Design Systems
- Front-End Development
- Open Source
- React
- UI Components
- Visual Testing
website: https://storybook.js.org/
---
