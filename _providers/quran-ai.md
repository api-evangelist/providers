---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Streamable HTTP MCP server for grounded Quran study: fetch and search Quran text, translations and tafsir by edition, word morphology, paradigm and concordance tools, Quran structural metadata,'
  name: quran.ai MCP Server
  slug: quran-ai-mcp-server
artifact_total: 10
common:
- group: company
  title: ''
  type: Newsroom
  url: https://quran.ai/media/falaq-root.mp4
- group: commercial
  href: https://artifacts.apis.io/quran-ai/plans/quran-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quran-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/quran-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/quran-ai/components/quran-ai-components.yml
  title: ''
  type: Components
  url: components/quran-ai-components.yml
- group: design
  href: https://artifacts.apis.io/quran-ai/conventions/quran-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/quran-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/quran-ai/authentication/quran-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quran-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/quran-ai/scopes/quran-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/quran-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/quran-ai/lifecycle/quran-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/quran-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/quran-ai/errors/quran-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/quran-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/quran-ai/conformance/quran-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quran-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/quran-ai/well-known/quran-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quran-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/quran-ai/hosts/quran-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/quran-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/quran-ai/integrations/quran-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/quran-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/quran-ai/vendors/quran-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/quran-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/quran-ai/packages/quran-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/quran-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/quran-ai/packages/quran-ai-packages.yml
  title: ''
  type: Packages
  url: packages/quran-ai-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://quran.ai/docs#hero
- group: auth
  href: https://artifacts.apis.io/quran-ai/security/quran-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quran-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quran.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://quran.ai/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/quran
- group: operate
  title: ''
  type: Support
  url: https://quran.ai/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quran.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quran.ai/privacy
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/quran/quran-mcp
- group: agent
  href: https://artifacts.apis.io/quran-ai/mcp/quran-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/quran-ai-mcp.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://quran.ai/privacy
created: '2026-12-24'
description: quran.ai is Quran Foundation's grounded Quran study service for AI assistants. It runs a free, remote Model Context Protocol server at https://quran.ai/mcp (no API key required) that returns canonical Quranic Arabic text, verified translations, named tafsir commentary and word-level morphology, paradigms and concordance, so ChatGPT, Claude and other MCP clients can answer Quran questions with citations. It also serves an interactive AI-enhanced mushaf reader as an MCP App, optional Quran Foundation sign-in for synced notes and settings, and packaged agent skills; the server source is published on GitHub under the Quran Foundation General Public License.
image: https://quran.ai/og-image.png?v=20261004
layout: provider
mcp_servers:
- description: Remote MCP server at quran.ai over streamable HTTP; 37 tools listed.
  name: quran.ai MCP Server
  slug: quran-ai
modified: '2026-12-24'
name: quran.ai
nav: Providers
network: true
overview: 'quran.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Quran, Islam, Religion, and MCP.


  quran.ai''s developer surface includes authentication, getting-started guide, documentation, support, and 23 more developer resources.'
plans:
- name: quran.ai Plans Pricing
  plan_count: 1
  slug: quran-ai-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: quran.ai Rate Limits
  slug: quran-ai-rate-limits
scopes:
- name: quran.ai Scopes
  scope_count: 3
  slug: quran-ai-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 18.4
      score: 30.5
      weight: 0.15
    base: 26.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.66
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 70.0
    operational_transparency: 4.8
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 30.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: quran.ai Authentication
  slug: quran-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: quran.ai Domain Security
  slug: quran-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: grounding-rules
  slug: quran-ai-grounding-rules
  url: https://artifacts.apis.io/quran-ai/skills/quran-ai-grounding-rules.md
- name: interactive-study
  slug: quran-ai-interactive-study
  url: https://artifacts.apis.io/quran-ai/skills/quran-ai-interactive-study.md
- name: onboarding
  slug: quran-ai-onboarding
  url: https://artifacts.apis.io/quran-ai/skills/quran-ai-onboarding.md
slug: quran-ai
tags:
- Company
- Quran
- Islam
- Religion
- MCP
- Artificial Intelligence
- Education
- Arabic
- Tafsir
website: https://quran.ai/
---
