---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The other direction of the CI HUB platform. A DAM, MAM, PIM, CMS, stock or cloud-storage vendor writes an integration that translates its own proprietary API into CI HUB's handler format using defineI
  name: CI HUB Integration SDK
  slug: integration-sdk
- description: A hosted, remote Model Context Protocol server that gives an AI client governed access to the DAM systems a user has connected through CI HUB. It exposes core system, asset and folder tools — provider
  name: CI HUB MCP Server (Bright AI Connector)
  slug: mcp
- baseURL: https://live.ci-hub.com/api/v1
  baseurl_source: declared
  description: The Assets API from CI HUB — 4 operation(s) for assets.
  name: CI HUB Assets API
  phrasing_intents:
  - id: searchAssetsSdk
    intent: Search assets across the connected DAM
    question: How do I find a logo in the connected DAM with a keyword?
  - id: searchSimilarAssetsSdk
    intent: Find assets similar to a reference image
    question: Can I find images similar to a sample image I upload?
  - id: getFolderSdk
    intent: Browse a folder's contents
    question: What assets and subfolders are inside a given folder?
  - id: getAssetSdk
    intent: Get an asset's metadata
    question: How do I get the metadata and thumbnail URL for one asset?
  - id: getAssetVersionsSdk
    intent: List an asset's version history
    question: What versions exist for a given asset?
  phrasing_ops: 5
  slug: ci-hub-assets-api
- baseURL: https://live.ci-hub.com/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Auth API from CI HUB — 6 operation(s) for auth.
  name: CI HUB Auth API
  phrasing_intents:
  - id: exchangeToken
    intent: Exchange a partner JWT for CI HUB tokens
    question: How do I get a CI HUB access token for the first time?
  - id: checkTokenSdk
    intent: Check an active session token
    question: Is my current session still valid?
  - id: refreshTokenSdk
    intent: Renew a session
    question: How do I keep a session alive after it expires?
  - id: logoutSdk
    intent: End a partner session
    question: How do I end a partner session?
  - id: getProvidersSdk
    intent: List DAM providers available to the user
    question: Which DAM providers can my user connect to?
  - id: damLoginPoll
    intent: Poll for a DAM login result
    question: Did the end user finish signing in to the DAM?
  - id: damLoginInitiate
    intent: Start a DAM login
    question: How do I start a login to a DAM?
  phrasing_ops: 7
  slug: ci-hub-auth-api
- baseURL: https://live.ci-hub.com/api/v1
  baseurl_source: declared
  description: The System API from CI HUB — 1 operation(s) for system.
  name: CI HUB System API
  phrasing_intents:
  - id: getProviderInfoSdk
    intent: Get runtime details of the connected DAM provider
    question: What search filters and provider settings does the connected DAM connection expose?
  phrasing_ops: 1
  slug: ci-hub-system-api
artifact_total: 17
collections:
- collection_type: open
  name: CI HUB Access SDK API
  slug: open-ci-hub-access
common:
- group: operate
  href: https://artifacts.apis.io/ci-hub/rate-limits/ci-hub-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ci-hub-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://ci-hub.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/ci-hub/overlays/ci-hub-access-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ci-hub-access-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://ci-hub.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ci-hub.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ci-hub.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developer.ci-hub.com/access
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.ci-hub.com/access/getting-started
- group: operate
  title: ''
  type: Support
  url: https://ci-hub.com/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.ci-hub.com/
- group: company
  title: ''
  type: Blog
  url: https://ci-hub.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CI-HUB-GmbH
- group: commercial
  title: ''
  type: Pricing
  url: https://ci-hub.com/pricing
- group: commercial
  href: https://artifacts.apis.io/ci-hub/plans/ci-hub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ci-hub-plans-pricing.yml
- group: start
  title: ''
  type: SignUp
  url: https://ci-hub.com/start-free-trial
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ci-hub.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ci-hub.com/legal/privacy-policy
- group: build
  href: https://artifacts.apis.io/ci-hub/packages/ci-hub-packages.yml
  title: ''
  type: Packages
  url: packages/ci-hub-packages.yml
- group: build
  href: https://artifacts.apis.io/ci-hub/packages/ci-hub-packages.yml
  title: ''
  type: SDKs
  url: packages/ci-hub-packages.yml
- group: build
  href: https://artifacts.apis.io/ci-hub/cli/ci-hub-cli.yml
  title: ''
  type: CLI
  url: cli/ci-hub-cli.yml
- group: design
  href: https://artifacts.apis.io/ci-hub/conventions/ci-hub-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ci-hub-conventions.yml
- group: agent
  href: https://artifacts.apis.io/ci-hub/llms/ci-hub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ci-hub-llms.txt
- group: design
  href: https://artifacts.apis.io/ci-hub/lifecycle/ci-hub-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ci-hub-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ci-hub/conformance/ci-hub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ci-hub-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ci-hub/well-known/ci-hub-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ci-hub-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ci-hub/security/ci-hub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ci-hub-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ci-hub/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/ci-hub/terms/ci-hub-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ci-hub-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ci-hub/privacy/ci-hub-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ci-hub-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ci-hub/eligibility/ci-hub-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ci-hub-eligibility.yml
created: '2026-08-12'
description: 'CI HUB (CI HUB GmbH, Berlin) builds the connector layer between digital asset repositories and the applications creative and marketing teams actually work in. Its Connector plugs Adobe Creative Cloud, Microsoft 365, Google Workspace, Figma, Sketch, Canva, WordPress, SharePoint, Salesforce and Asana into more than 60 DAM, MAM, PIM, CMS, stock and cloud-storage systems through one uniform panel, so an asset is placed, relinked and version-checked without leaving the design or document. For developers CI HUB publishes two SDKs at developer.ci-hub.com. The Access SDK is an HTTP API under /api/v1 that lets a partner platform embed that same connectivity: a partner backend signs an RS256 JWT, exchanges it for a CI HUB session, connects an end user to a DAM provider, then browses, searches and reads assets over one contract regardless of which DAM is behind it. The Integration SDK runs the other direction, letting a DAM, PIM or storage vendor translate its own API into CI HUB''s handler
  format and appear in every CI HUB connector. CI HUB also operates a hosted MCP server (mcp.ci-hub.com, marketed as the Bright AI Connector) that exposes governed, permission-mapped DAM search and asset operations to ChatGPT, Claude, Gemini, Microsoft Copilot and any other MCP-compatible client.'
finops:
- has_sources: true
  method: derived
  name: CI HUB Finops
  primary_unit: license (one person, up to 3 computers)
  service_category: ''
  slug: ci-hub-finops
  template: false
image: https://ci-hub.com/hubfs/CI-HUB_logo-new.svg
layout: provider
mcp_servers:
- description: A hosted, remote MCP server that gives an AI client governed access to whichever DAM, PIM, CMS or cloud-storage systems the end user has connected through CI HUB. The pitch is a governance layer rathe
  name: CI HUB MCP Server
  slug: ci-hub-mcp-server
modified: '2026-10-06'
name: CI HUB
nav: Providers
network: true
overview: 'CI HUB publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Assets API, Auth API, System API, and 2 more. Tagged areas include Company, Digital Asset Management, Content Management, Product Information Management, and Integration.


  The CI HUB catalog on APIs.io includes 1 Spectral governance ruleset.


  CI HUB''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 23 more developer resources.'
plans:
- name: CI HUB Plans Pricing
  plan_count: 11
  slug: ci-hub-plans-pricing
- name: CI HUB Price Estimates
  plan_count: 0
  slug: ci-hub-price-estimates
random_paper: 8
rate_limits:
- limit_count: 2
  name: CI HUB Rate Limits
  slug: ci-hub-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: CI HUB API Rules
  rule_count: 68
  severity_counts:
    error: 63
    hint: 0
    info: 4
    warn: 1
  slug: ci-hub-rules
scopes:
- name: CI HUB Scopes
  scope_count: 1
  slug: ci-hub-scopes
  summary_line: 1 scope
score:
  band: exemplar
  composite: 66.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.59
  coverage:
    artifact_dirs: 37
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 31.8
    contract_quality: 68.1
    developer_ergonomics: 80.8
    discoverability: 75.0
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 66.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ci-hub/ci-hub-2026-08-17T080817.png
security:
- kind: authentication
  name: CI HUB Authentication
  slug: ci-hub-authentication
  summary_line: http/apiKey/oauth2 · 0 schemes
- kind: domain-security
  name: CI HUB Domain Security
  slug: ci-hub-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: ci-hub-connect-a-dam
  slug: ci-hub-connect-a-dam
  url: https://artifacts.apis.io/ci-hub/skills/ci-hub-connect-a-dam.md
- name: ci-hub-find-and-fetch-an-asset
  slug: ci-hub-find-and-fetch-an-asset
  url: https://artifacts.apis.io/ci-hub/skills/ci-hub-find-and-fetch-an-asset.md
slug: ci-hub
tags:
- Company
- Digital Asset Management
- Content Management
- Product Information Management
- Integration
- Connectors
- Creative Tools
- Marketing
- Brand Management
- MCP
- Cloud Storage
- Germany
website: https://ci-hub.com/
---
