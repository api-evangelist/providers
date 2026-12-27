---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
- description: Programmatic TypeScript / JavaScript API for building VS Code extensions. The Extension API exposes editor UI, language features, debugging adapters, themes, webviews, source control providers, tasks,
  name: Visual Studio Code Extension API
  slug: extension-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/visual-studio-code/plans/visual-studio-code-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/visual-studio-code-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/microsoft/vscode/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/visual-studio-code/security/visual-studio-code-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/visual-studio-code-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://code.visualstudio.com/docs/supporting/faq
- group: design
  href: https://artifacts.apis.io/visual-studio-code/lifecycle/visual-studio-code-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/visual-studio-code-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/visual-studio-code/cli/visual-studio-code-cli.yml
  title: ''
  type: CLI
  url: cli/visual-studio-code-cli.yml
- group: operate
  href: https://artifacts.apis.io/visual-studio-code/changelog/visual-studio-code-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/visual-studio-code-changelog.yml
- group: agent
  href: https://artifacts.apis.io/visual-studio-code/llms/visual-studio-code-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/visual-studio-code-llms.txt
- group: other
  href: https://artifacts.apis.io/visual-studio-code/hosts/visual-studio-code-hosts.yml
  title: ''
  type: Hosts
  url: hosts/visual-studio-code-hosts.yml
- group: build
  href: https://artifacts.apis.io/visual-studio-code/integrations/visual-studio-code-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/visual-studio-code-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/visual-studio-code/packages/visual-studio-code-packages.yml
  title: ''
  type: SDKs
  url: packages/visual-studio-code-packages.yml
- group: build
  href: https://artifacts.apis.io/visual-studio-code/packages/visual-studio-code-packages.yml
  title: ''
  type: Packages
  url: packages/visual-studio-code-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://github.com/github-copilot/signup
- group: start
  title: ''
  type: GettingStarted
  url: https://code.visualstudio.com/docs/agents/quickstart
- group: auth
  href: https://artifacts.apis.io/visual-studio-code/security/visual-studio-code-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/visual-studio-code-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/vs-code
- group: company
  title: ''
  type: Website
  url: https://code.visualstudio.com
- group: docs
  title: ''
  type: Documentation
  url: https://code.visualstudio.com/docs
- group: other
  title: ''
  type: Download
  url: https://code.visualstudio.com/download
- group: build
  title: ''
  type: GitHub
  url: https://github.com/microsoft/vscode
- group: other
  title: ''
  type: Marketplace
  url: https://marketplace.visualstudio.com/vscode
- group: operate
  title: ''
  type: Issue Tracker
  url: https://github.com/microsoft/vscode/issues
- group: company
  title: ''
  type: Blog
  url: https://code.visualstudio.com/blogs
- group: operate
  title: ''
  type: ChangeLog
  url: https://code.visualstudio.com/updates
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/microsoft
- group: docs
  title: ''
  type: APIReference
  url: https://code.visualstudio.com/api/references/vscode-api
coverage:
  checked: '2026-11-12'
  detail: VS Code's Extension API is an in-process TypeScript interface documented at code.visualstudio.com/api, with no HTTP contract, OpenAPI, GraphQL or MCP server published on any probed host.
  evidence:
  - status: 200
    url: https://code.visualstudio.com/api/references/vscode-api
  - status: 200
    url: https://code.visualstudio.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-11'
description: Visual Studio Code is a free, open-source, cross-platform code editor developed by Microsoft for Windows, Linux, macOS, and the web, built on the MIT-licensed Code - OSS project and distinguished by features such as IntelliSense, debugging, integrated Git, and a marketplace with tens of thousands of extensions. VS Code is not a SaaS REST API; instead, developers extend the editor through the Extension API, a TypeScript / JavaScript programmatic interface that exposes nearly every aspect of the editor for customization. This index points to the Extension API documentation and surrounding developer resources.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/visual-studio-code.png
layout: provider
modified: '2026-11-04'
name: Visual Studio Code
nav: Providers
network: true
overview: 'Visual Studio Code is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Code Editor, Developer Tools, IDE, Open Source, and Extension API.


  Visual Studio Code''s developer surface includes CLI, changelog, signup flow, getting-started guide, documentation, GitHub presence, engineering blog, and 19 more developer resources.'
plans:
- name: Visual Studio Code Plans Pricing
  plan_count: 1
  slug: visual-studio-code-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 25.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.81
  coverage:
    artifact_dirs: 15
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 64.3
    operational_transparency: 35.7
  previous_composite: 25.8
  provenance: null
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
screenshot: https://apis.io/screenshots/visual-studio-code/visual-studio-code-2026-06-20T201102.png
security:
- kind: domain-security
  name: Visual Studio Code Domain Security
  slug: visual-studio-code-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Visual Studio Code Vulnerability Disclosure
  slug: visual-studio-code-vulnerability-disclosure
  summary_line: no policy recorded
slug: visual-studio-code
tags:
- Code Editor
- Developer Tools
- IDE
- Open Source
- Extension API
- Microsoft
website: https://code.visualstudio.com
---
