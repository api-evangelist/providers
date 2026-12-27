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
    cli: quarter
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Mailchimp Open Commerce (Reaction Commerce) GraphQL API — a modular, plugin-based headless commerce API covering carts, orders, catalogs, shops, accounts, surcharges and more. Self-hosted; a local
  name: Open Commerce GraphQL API
  slug: open-commerce-graphql-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/reaction-commerce/security/reaction-commerce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reaction-commerce-domain-security.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/reactioncommerce/reaction/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/reactioncommerce/reaction/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/reactioncommerce/reaction/blob/trunk/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/reactioncommerce/reaction/blob/trunk/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/reactioncommerce/reaction/blob/trunk/CONTRIBUTING.md
- group: commercial
  title: GPL-3.0
  type: License
  url: https://github.com/reactioncommerce/reaction/blob/trunk/LICENSE
- group: company
  title: ''
  type: Website
  url: https://mailchimp.com/developer/open-commerce/
- group: docs
  title: ''
  type: Documentation
  url: https://mailchimp.com/developer/open-commerce/docs/fundamentals/
- group: docs
  title: ''
  type: APIReference
  url: https://mailchimp.com/developer/open-commerce/api/graphql/
- group: start
  title: ''
  type: GettingStarted
  url: https://mailchimp.com/developer/open-commerce/guides/quick-start/
- group: start
  title: ''
  type: Sandbox
  url: https://mailchimp.com/developer/open-commerce/playground/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/reactioncommerce
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/reactioncommerce/reaction
- group: build
  href: https://artifacts.apis.io/reaction-commerce/packages/reaction-commerce-packages.yml
  title: ''
  type: Packages
  url: packages/reaction-commerce-packages.yml
- group: build
  href: https://artifacts.apis.io/reaction-commerce/packages/reaction-commerce-packages.yml
  title: ''
  type: SDKs
  url: packages/reaction-commerce-packages.yml
- group: build
  href: https://artifacts.apis.io/reaction-commerce/cli/reaction-commerce-cli.yml
  title: ''
  type: CLI
  url: cli/reaction-commerce-cli.yml
- group: design
  href: https://artifacts.apis.io/reaction-commerce/components/reaction-commerce-components.yml
  title: ''
  type: Components
  url: components/reaction-commerce-components.yml
- group: agent
  href: https://artifacts.apis.io/reaction-commerce/well-known/reaction-commerce-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reaction-commerce-well-known.yml
- group: auth
  href: https://artifacts.apis.io/reaction-commerce/well-known/reaction-commerce-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/reaction-commerce-security.txt
- group: auth
  href: https://artifacts.apis.io/reaction-commerce/security/reaction-commerce-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/reaction-commerce-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://mailchimp.com/about/security/#Responsible_Disclosure
- group: design
  href: https://artifacts.apis.io/reaction-commerce/lifecycle/reaction-commerce-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/reaction-commerce-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/reaction-commerce/llms/reaction-commerce-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reaction-commerce-llms.txt
created: '2026-07-17'
description: Reaction Commerce is an open-source, API-first, headless commerce platform built with Node.js, React and GraphQL and deployed via Docker and Kubernetes. Acquired by Mailchimp in 2020, it was rebranded as Mailchimp Open Commerce and offered a modular, plugin-based GraphQL API stack aimed at technical, growth-minded retailers. The core `reaction` platform is now discontinued, but its developer documentation, GraphQL API reference, CLI and npm packages remain published under the @reactioncommerce scope. The API is GraphQL and self-hosted; a default local instance exposes its endpoint at http://localhost:3000/graphql, and an interactive GraphQL Playground is provided in the developer docs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reaction-commerce.png
layout: provider
modified: '2026-07-20'
name: Reaction Commerce
nav: Providers
network: true
overview: 'Reaction Commerce is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Commerce, E-Commerce, and Headless Commerce.


  Reaction Commerce''s developer surface includes documentation, API reference, getting-started guide, sandbox, CLI, and 19 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    - against: base
      contribution: 8.57
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.94
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 28.6
  open_source:
    applies: true
    score: 100.0
  previous_composite: 22.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/reaction-commerce/reaction-commerce-2026-09-02T152945.png
security:
- kind: domain-security
  name: Reaction Commerce Domain Security
  slug: reaction-commerce-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Reaction Commerce Vulnerability Disclosure
  slug: reaction-commerce-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: reaction-commerce
tags:
- Company
- Enterprise
- Commerce
- E-Commerce
- Headless Commerce
- Open Source
- GraphQL
- Storefront
- Retail
website: https://mailchimp.com/developer/open-commerce/
---
