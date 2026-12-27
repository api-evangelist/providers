---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - '{''url'': ''https://www.koi.ai/'', ''status'': 301, ''note'': ''declared website redirects to https://www.paloaltonetworks.com/cortex/agentic-endpoint-security — a different registrable domain (koi.ai -> paloaltonetworks.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.extensiontotal.com/api
  baseurl_source: declared
  description: Extension risk assessment.
  name: Koi Security Risk API
  slug: koi-security-risk-api
artifact_total: 6
collections:
- collection_type: open
  name: ExtensionTotal Risk API
  slug: open-koi-security-risk-api
common:
- group: other
  href: https://artifacts.apis.io/koi-security/capabilities/koi-security-capability-edges.yml
  title: Koi Security Business Capability Map
  type: CapabilityMap
  url: capabilities/koi-security-capability-edges.yml
- group: other
  title: Palo Alto Networks
  type: ParentCompany
  url: https://apis.io/providers/palo-alto-networks/
- group: other
  href: https://artifacts.apis.io/koi-security/overlays/koi-security-extensiontotal-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/koi-security-extensiontotal-overlay.yaml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/extensiontotal/extensiontotal-vscode/issues
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/extensiontotal/extensiontotal-vscode/blob/main/.github/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/extensiontotal/extensiontotal-vscode/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://www.koi.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.koi.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.koi.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://www.koi.ai/blog/6-6-uncover-hidden-risks-cisos-guide-to-using-extensiontotal-api-for-your-organization
- group: company
  title: ''
  type: Blog
  url: https://www.koi.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/koi-security
- group: start
  title: ''
  type: SignUp
  url: https://www.koi.ai/get-a-demo
- group: operate
  title: ''
  type: Support
  url: https://www.koi.ai/chat-with-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.koi.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.koi.ai/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.koi.ai/
- group: design
  href: https://artifacts.apis.io/koi-security/lifecycle/koi-security-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/koi-security-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/koi-security/authentication/koi-security-authentication.yml
  title: ''
  type: Authentication
  url: authentication/koi-security-authentication.yml
- group: design
  href: https://artifacts.apis.io/koi-security/conventions/koi-security-conventions.yml
  title: ''
  type: Conventions
  url: conventions/koi-security-conventions.yml
- group: design
  href: https://artifacts.apis.io/koi-security/errors/koi-security-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/koi-security-problem-types.yml
- group: design
  href: https://artifacts.apis.io/koi-security/conformance/koi-security-conformance.yml
  title: ''
  type: Conformance
  url: conformance/koi-security-conformance.yml
- group: design
  href: https://artifacts.apis.io/koi-security/data-model/koi-security-data-model.yml
  title: ''
  type: DataModel
  url: data-model/koi-security-data-model.yml
- group: build
  href: https://artifacts.apis.io/koi-security/packages/koi-security-packages.yml
  title: ''
  type: Packages
  url: packages/koi-security-packages.yml
- group: agent
  href: https://artifacts.apis.io/koi-security/well-known/koi-security-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/koi-security-well-known.yml
- group: auth
  href: https://artifacts.apis.io/koi-security/security/koi-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/koi-security-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/koi-security/mcp/koi-security-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/koi-security-mcp.yml
- group: agent
  href: https://artifacts.apis.io/koi-security/llms/koi-security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/koi-security-llms.txt
- group: agent
  href: https://artifacts.apis.io/koi-security/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: 'Koi (formerly Koi Security, now operating as koi.ai) is an endpoint security platform built for non-binary software — browser extensions, IDE and editor extensions, open-source packages, MCP servers, AI models, AI agents, and containers — the install surface that traditional EDR and MDM tooling was never designed to govern. The platform ships three products: Koi Endpoint (agentless discovery and governance of every binary and non-binary install across macOS, Windows, and Linux), Koi Wings (continuous risk evaluation of code, behavior, publisher ownership changes, and update channels), and Koi Gateway (a network-based gate in front of marketplaces, app stores, and registries). Koi is widely known for the security research it publishes on software supply-chain attacks including GlassWorm, Shai-Hulud, PhantomRaven, GreedyBear, and the first malicious MCP server found in the wild. Koi also operates ExtensionTotal, a free community risk-scoring service for Visual Studio Code extensions
  that exposes a public HTTP API and a first-party VS Code extension. Koi raised $48M and has been acquired by Palo Alto Networks.'
image: https://cdn.prod.website-files.com/67bf17e426d92bdda54af956/689d7637775a71fd67d69618_link%20image.png
layout: provider
modified: '2026-07-19'
name: Koi Security
nav: Providers
network: true
overview: 'Koi Security publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Risk API. Tagged areas include Company, Security, Endpoint Security, Supply Chain Security, and Browser Extension.


  The Koi Security catalog on APIs.io includes 1 Spectral governance ruleset.


  Koi Security''s developer surface includes documentation, API reference, engineering blog, signup flow, support, authentication, and 23 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Koi Security API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: koi-security-rules
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: base
      contribution: -0.39
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.57
  coverage:
    artifact_dirs: 22
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 60.7
    developer_ergonomics: 13.4
    discoverability: 73.2
    operational_transparency: 11.9
  open_source:
    applies: true
    score: 25.0
  previous_composite: 27.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/koi-security/koi-security-2026-07-25T224118.png
security:
- kind: authentication
  name: Koi Security Authentication
  slug: koi-security-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Koi Security Domain Security
  slug: koi-security-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Screen a VS Code extension for risk with ExtensionTotal
  slug: koi-security-screen-extension-risk
  url: https://artifacts.apis.io/koi-security/skills/koi-security-screen-extension-risk.md
slug: koi-security
tags:
- Company
- Security
- Endpoint Security
- Supply Chain Security
- Browser Extension
- Developer Tools
- Threat Intelligence
- MCP Security
- Risk Scoring
website: https://www.koi.ai/
---
