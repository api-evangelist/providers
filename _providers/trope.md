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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
  score: 7.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/trope/security/trope-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trope-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/trope/mcp/trope-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trope-mcp.yml
- group: agent
  href: https://artifacts.apis.io/trope/llms/trope-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trope-llms.txt
- group: build
  href: https://artifacts.apis.io/trope/cli/trope-cli.yml
  title: ''
  type: CLI
  url: cli/trope-cli.yml
- group: build
  href: https://artifacts.apis.io/trope/packages/trope-packages.yml
  title: ''
  type: Packages
  url: packages/trope-packages.yml
- group: operate
  href: https://artifacts.apis.io/trope/changelog/trope-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trope-changelog.yml
- group: auth
  href: https://artifacts.apis.io/trope/security/trope-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/trope-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://trope.ai
- group: start
  title: ''
  type: Login
  url: https://trope.ai/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trope.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trope.ai/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:founders@trope.ai
- group: company
  title: ''
  type: Blog
  url: https://trope.ai/resources
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tropeai
- group: company
  title: ''
  type: Twitter
  url: https://x.com/trope_ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tropeai
- group: commercial
  href: https://artifacts.apis.io/trope/terms/trope-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trope-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trope/privacy/trope-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trope-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/trope/eligibility/trope-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/trope-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tropeai/trope-cua
created: '2026-07-17'
description: Trope is an AI-native platform that helps ERP implementation partners deliver successful implementations faster, deploying AI agents across discovery, requirements, fit-gap analysis, data migration, approval workflows, UAT scripts, training guides, documentation, and go-live readiness — built for Microsoft Dynamics 365 Business Central consultancies and other implementation teams. Trope also maintains Trope CUA, an open-source MCP-native computer-use agent for background desktop automation on Windows and macOS. Y Combinator Summer 2026 batch, based in San Francisco.
image: https://trope.ai/images/og-image-trope-preview.png
layout: provider
mcp_servers:
- description: 'Trope publishes Trope CUA, an open-source (MIT) MCP-native computer-use agent for background desktop automation on Windows and macOS. It exposes target-window screenshots, accessibility trees, action '
  name: Trope MCP Server
  slug: trope-cua
modified: '2026-07-21'
name: Trope
nav: Providers
network: true
overview: 'Trope is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Agents, ERP, and Enterprise Software.


  Trope''s developer surface includes CLI, changelog, support, engineering blog, and 16 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    base: 20.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.98
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.2
    discoverability: 55.0
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 21.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trope/trope-2026-09-02T164314.png
security:
- kind: domain-security
  name: Trope Domain Security
  slug: trope-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Trope Trust Center
  slug: trope-trust-center
  summary_line: trust center published
slug: trope
tags:
- Company
- Artificial Intelligence
- Agents
- ERP
- Enterprise Software
- Computer Use
- MCP
- Automation
website: https://trope.ai
---
