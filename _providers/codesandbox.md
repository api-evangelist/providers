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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 24.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 2
  name: CodeSandbox Agentic Access
  operation_count: 27
  slug: codesandbox-agentic-access
  summary_line: 27 operations · 20 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: The Define API allows programmatic creation of browser sandboxes from code files, useful for documentation sites and code examples that need to generate a sandbox on the fly. Supports both GET and POS
  name: CodeSandbox Define API
  slug: define-api
- description: Sandpack is an open-source component toolkit for creating live-running code editing experiences powered by CodeSandbox. It supports React via @codesandbox/sandpack-react and plain JavaScript via @code
  name: Sandpack Embed Toolkit
  slug: sandpack
- baseURL: https://api.codesandbox.io
  baseurl_source: declared
  description: API metadata and auth context
  name: CodeSandbox Meta API
  slug: codesandbox-meta-api
- baseURL: https://api.codesandbox.io
  baseurl_source: declared
  description: Trusted preview host management
  name: CodeSandbox Preview Host API
  slug: codesandbox-preview-host-api
- baseURL: https://api.codesandbox.io
  baseurl_source: declared
  description: Preview token management for private sandboxes
  name: CodeSandbox Preview Token API
  slug: codesandbox-preview-token-api
- baseURL: https://api.codesandbox.io
  baseurl_source: declared
  description: Browser and VM sandbox management
  name: CodeSandbox Sandbox API
  slug: codesandbox-sandbox-api
- baseURL: https://api.codesandbox.io
  baseurl_source: declared
  description: Sandbox template management
  name: CodeSandbox Templates API
  slug: codesandbox-templates-api
- baseURL: https://api.codesandbox.io
  baseurl_source: declared
  description: API token management
  name: CodeSandbox Token API
  slug: codesandbox-token-api
- baseURL: https://api.codesandbox.io
  baseurl_source: declared
  description: Virtual machine lifecycle management
  name: CodeSandbox Vm API
  slug: codesandbox-vm-api
- baseURL: https://api.codesandbox.io
  baseurl_source: declared
  description: Workspace and organization management
  name: CodeSandbox Workspace API
  slug: codesandbox-workspace-api
artifact_total: 42
collections:
- collection_type: open
  name: CodeSandbox meta API
  slug: open-codesandbox-meta-api
- collection_type: open
  name: CodeSandbox meta sandbox API
  slug: open-codesandbox-sandbox-api
- collection_type: open
  name: CodeSandbox meta templates API
  slug: open-codesandbox-templates-api
- collection_type: open
  name: CodeSandbox meta token API
  slug: open-codesandbox-token-api
- collection_type: open
  name: CodeSandbox meta vm API
  slug: open-codesandbox-vm-api
- collection_type: open
  name: CodeSandbox meta workspace API
  slug: open-codesandbox-workspace-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/codesandbox/overview
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/codesandbox/sandpack/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/codesandbox/sandpack/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/codesandbox/sandpack/blob/main/CODE_OF_CONDUCT.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/codesandbox/sandpack/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/codesandbox/agentic-access/codesandbox-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/codesandbox-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/codesandbox/security/codesandbox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codesandbox-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/codesandbox/authentication/codesandbox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/codesandbox-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://codesandbox.io
- group: docs
  title: ''
  type: Documentation
  url: https://codesandbox.io/docs/learn
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/codesandbox
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/codesandbox
- group: other
  title: ''
  type: X
  url: https://x.com/codesandbox
- group: company
  title: ''
  type: Blog
  url: https://codesandbox.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://codesandbox.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://codesandbox.io/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.codesandbox.io
- group: commercial
  href: https://artifacts.apis.io/codesandbox/plans/codesandbox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/codesandbox-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/codesandbox/rate-limits/codesandbox-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/codesandbox-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/codesandbox/finops/codesandbox-finops.yml
  title: ''
  type: FinOps
  url: finops/codesandbox-finops.yml
- group: commercial
  href: https://artifacts.apis.io/codesandbox/data-license/codesandbox-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/codesandbox-data-license.yml
created: '2026-06-12'
description: CodeSandbox is a browser-based development environment platform that enables developers to create, share, and collaborate on interactive coding sandboxes instantly in the browser. The platform provides a cloud-based IDE with Firecracker microVM infrastructure that supports snapshotting, cloning, and running isolated development environments at scale. CodeSandbox offers the CodeSandbox SDK for programmatically spinning up AI sandboxes and development environments, the Sandpack component toolkit for embedding live-running code editing experiences, and a browser sandbox Define API for generating sandboxes on the fly from code examples. Trusted by over 4.5 million developers monthly, it serves individual developers, professional teams, and AI product builders needing concurrent sandboxed environments.
examples:
- key_count: 4
  name: CodeSandbox Sandbox Create Example
  slug: codesandbox-sandbox-create-example
- key_count: 4
  name: CodeSandbox Sandbox List Example
  slug: codesandbox-sandbox-list-example
- key_count: 4
  name: CodeSandbox Vm Create Session Example
  slug: codesandbox-vm-create-session-example
- key_count: 4
  name: CodeSandbox Vm Start Example
  slug: codesandbox-vm-start-example
finops:
- has_sources: true
  method: generated
  name: CodeSandbox Finops
  primary_unit: ''
  service_category: Developer Tools
  slug: codesandbox-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/codesandbox.png
json_schemas:
- name: MetaInformation
  property_count: 3
  slug: codesandbox-meta-information
- name: PreviewHostListResponse
  property_count: 3
  slug: codesandbox-preview-host-list-response
- name: PreviewHostRequest
  property_count: 1
  slug: codesandbox-preview-host-request
- name: PreviewToken
  property_count: 4
  slug: codesandbox-preview-token
- name: Sandbox
  property_count: 9
  slug: codesandbox-sandbox
- name: TemplateCreateRequest
  property_count: 4
  slug: codesandbox-template-create-request
- name: TemplateCreateResponse
  property_count: 3
  slug: codesandbox-template-create-response
- name: TokenCreateRequest
  property_count: 4
  slug: codesandbox-token-create-request
- name: TokenCreateResponse
  property_count: 3
  slug: codesandbox-token-create-response
- name: TokenUpdateRequest
  property_count: 4
  slug: codesandbox-token-update-request
- name: TokenUpdateResponse
  property_count: 3
  slug: codesandbox-token-update-response
- name: VMStartResponse
  property_count: 3
  slug: codesandbox-vm-start-response
- name: WorkspaceCreateRequest
  property_count: 1
  slug: codesandbox-workspace-create-request
- name: WorkspaceCreateResponse
  property_count: 3
  slug: codesandbox-workspace-create-response
jsonld:
- class_count: 0
  name: Codesandbox Context
  property_count: 46
  slug: codesandbox-context
layout: provider
modified: '2026-06-12'
name: CodeSandbox
nav: Providers
network: true
overview: 'CodeSandbox publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Meta API, Preview Host API, Preview Token API, and 7 more. Tagged areas include Developer Tools, Cloud IDE, Code Sandboxes, Browser Development, and AI Sandboxes.


  The CodeSandbox catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CodeSandbox''s developer surface includes authentication, documentation, engineering blog, changelog, pricing, and 16 more developer resources.'
plans:
- name: CodeSandbox Plans Pricing
  plan_count: 4
  slug: codesandbox-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 7
  name: CodeSandbox Rate Limits
  slug: codesandbox-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: CodeSandbox — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: codesandbox-jsonschema-spectral-rules
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: base
      contribution: 0.15
      facet: open_source
      score: 40.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.51
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 23.5
    contract_quality: 66.8
    developer_ergonomics: 24.4
    discoverability: 57.1
    operational_transparency: 38.1
  open_source:
    applies: true
    score: 40.0
  previous_composite: 37.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/codesandbox/codesandbox-2026-06-20T174706.png
security:
- kind: authentication
  name: CodeSandbox Authentication
  slug: codesandbox-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: CodeSandbox Domain Security
  slug: codesandbox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: codesandbox
tags:
- Developer Tools
- Cloud IDE
- Code Sandboxes
- Browser Development
- AI Sandboxes
- Code Embedding
website: https://codesandbox.io
---
