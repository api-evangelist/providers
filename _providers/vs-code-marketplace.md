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
    agent_skills: false
    agentic_access: derived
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
    openapi_examples: partial
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: VS Code Marketplace Agentic Access
  operation_count: 3
  slug: vs-code-marketplace-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://marketplace.visualstudio.com/_apis/public/gallery
  baseurl_source: declared
  description: Download extension assets including VSIX packages
  name: VS Code Marketplace Assets API
  slug: vs-code-marketplace-assets-api
- baseURL: https://marketplace.visualstudio.com/_apis/public/gallery
  baseurl_source: declared
  description: Query, search, and retrieve VS Code extensions from the Marketplace
  name: VS Code Marketplace Extensions API
  slug: vs-code-marketplace-extensions-api
- baseURL: https://marketplace.visualstudio.com/_apis/public/gallery
  baseurl_source: declared
  description: Publisher management and information
  name: VS Code Marketplace Publishers API
  slug: vs-code-marketplace-publishers-api
artifact_total: 19
collections:
- collection_type: open
  name: VS Code Marketplace Gallery Assets API
  slug: open-vs-code-marketplace-assets-api
- collection_type: open
  name: VS Code Marketplace Gallery Assets Extensions API
  slug: open-vs-code-marketplace-extensions-api
- collection_type: open
  name: VS Code Marketplace Gallery API
  slug: open-vs-code-marketplace-gallery-api
- collection_type: open
  name: VS Code Marketplace Gallery Assets Publishers API
  slug: open-vs-code-marketplace-publishers-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/vs-code-marketplace/overview
- group: commercial
  href: https://artifacts.apis.io/vs-code-marketplace/plans/vs-code-marketplace-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vs-code-marketplace-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vs-code-marketplace/rate-limits/vs-code-marketplace-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vs-code-marketplace-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vs-code-marketplace/finops/vs-code-marketplace-finops.yml
  title: ''
  type: FinOps
  url: finops/vs-code-marketplace-finops.yml
- group: agent
  href: https://artifacts.apis.io/vs-code-marketplace/agentic-access/vs-code-marketplace-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vs-code-marketplace-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vs-code-marketplace/security/vs-code-marketplace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vs-code-marketplace-domain-security.yml
- group: company
  title: VS Code Marketplace Website
  type: Website
  url: https://marketplace.visualstudio.com/
- group: docs
  title: Documentation
  type: Documentation
  url: https://code.visualstudio.com/docs
- group: docs
  title: Publishing Extensions Guide
  type: Guide
  url: https://code.visualstudio.com/api/working-with-extensions/publishing-extension
- group: start
  title: Publisher Management
  type: Portal
  url: https://marketplace.visualstudio.com/manage
- group: docs
  title: Extension API Documentation
  type: Documentation
  url: https://code.visualstudio.com/api
- group: start
  title: Getting Started
  type: GettingStarted
  url: https://code.visualstudio.com/api/get-started/your-first-extension
- group: other
  title: VS Code Extensions
  type: Catalog
  url: https://marketplace.visualstudio.com/VSCode
- group: operate
  title: Release Notes
  type: ChangeLog
  url: https://code.visualstudio.com/updates
- group: company
  title: Blog
  type: Blog
  url: https://code.visualstudio.com/blogs
- group: build
  title: GitHub
  type: GitHub
  url: https://github.com/microsoft/vscode
- group: operate
  title: GitHub Issues
  type: IssueTracker
  url: https://github.com/microsoft/vscode/issues
- group: operate
  title: Community
  type: Community
  url: https://code.visualstudio.com/community
- group: operate
  title: Stack Overflow
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/visual-studio-code
- group: other
  title: X (Twitter)
  type: X
  url: https://x.com/code
- group: company
  title: LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/showcase/microsoft-visual-studio-code
- group: learn
  title: YouTube
  type: YouTube
  url: https://www.youtube.com/@code
- group: commercial
  title: Terms of Use
  type: TermsOfService
  url: https://marketplace.visualstudio.com/policies/agree
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/privacystatement
created: '2024-01-01'
description: VS Code Marketplace is Microsoft's official extension marketplace for Visual Studio Code, offering thousands of extensions for languages, debuggers, themes, and developer tools. It provides a Gallery API for programmatically searching, discovering, and retrieving extension metadata, enabling integration with editors, tooling, and automation workflows.
examples:
- key_count: 5
  name: VS Code Marketplace Downloadextension Example
  slug: vs-code-marketplace-downloadExtension-example
- key_count: 4
  name: VS Code Marketplace Queryextensions Example
  slug: vs-code-marketplace-queryExtensions-example
finops:
- has_sources: false
  method: generated
  name: VS Code Marketplace Finops
  primary_unit: request
  service_category: API
  slug: vs-code-marketplace-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vs-code-marketplace.png
json_schemas:
- name: VS Code Marketplace Extension
  property_count: 14
  slug: vs-code-marketplace-extension
json_structures:
- name: VS Code Marketplace Extension Structure
  property_count: 0
  slug: vs-code-marketplace-extension-structure
jsonld:
- class_count: 0
  name: Vs Code Marketplace Context
  property_count: 8
  slug: vs-code-marketplace-context
layout: provider
modified: '2026-05-19'
name: VS Code Marketplace
nav: Providers
network: true
overview: 'VS Code Marketplace publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Assets API, Extensions API, and Publishers API. Tagged areas include Developer Tools, Extensions, IDE, and Microsoft.


  The VS Code Marketplace catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  VS Code Marketplace''s developer surface includes documentation, developer portal, getting-started guide, changelog, engineering blog, GitHub presence, Stack Overflow tag, and 17 more developer resources.'
plans:
- name: VS Code Marketplace Plans Pricing
  plan_count: 3
  slug: vs-code-marketplace-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: VS Code Marketplace Rate Limits
  slug: vs-code-marketplace-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: VS Code Marketplace — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: vs-code-marketplace-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: VS Code Marketplace API Rules
  rule_count: 9
  severity_counts:
    error: 2
    hint: 0
    info: 3
    warn: 4
  slug: vs-code-marketplace-rules
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.35
  coverage:
    artifact_dirs: 18
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 13.6
    contract_quality: 54.4
    developer_ergonomics: 38.4
    discoverability: 51.8
    operational_transparency: 26.2
  previous_composite: 35.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vs-code-marketplace/vs-code-marketplace-2026-06-20T201145.png
security:
- kind: domain-security
  name: VS Code Marketplace Domain Security
  slug: vs-code-marketplace-domain-security
  summary_line: TLSv1.3
slug: vs-code-marketplace
tags:
- Developer Tools
- Extensions
- IDE
- Microsoft
website: https://marketplace.visualstudio.com/
---
