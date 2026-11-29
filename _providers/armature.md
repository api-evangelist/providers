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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: true
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.8
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: 'Armature''s programmable surface: an ingest API fed by the TypeScript/Python/Go MCP-analytics SDKs, and a read-only hosted MCP server (mcp.armature.tech) that serves reconstructed sessions, use-case cl'
  name: Armature MCP Analytics
  slug: armature-mcp-analytics
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://www.armature.tech/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.armature.tech
- group: docs
  title: ''
  type: Documentation
  url: https://docs.armature.tech
- group: docs
  title: ''
  type: APIReference
  url: https://docs.armature.tech/armature-mcp/tools
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.armature.tech/quickstart
- group: start
  title: ''
  type: SignUp
  url: https://app.armature.tech
- group: start
  title: ''
  type: Login
  url: https://app.armature.tech
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/armature-tech
- group: operate
  title: ''
  type: Support
  url: mailto:contact@armature.tech
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.armature.tech/security/privacy
- group: build
  href: https://artifacts.apis.io/armature/packages/armature-packages.yml
  title: ''
  type: Packages
  url: packages/armature-packages.yml
- group: build
  href: https://artifacts.apis.io/armature/packages/armature-packages.yml
  title: ''
  type: SDKs
  url: packages/armature-packages.yml
- group: agent
  href: https://artifacts.apis.io/armature/mcp/armature-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/armature-mcp.yml
- group: agent
  href: https://artifacts.apis.io/armature/llms/armature-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/armature-llms.txt
- group: auth
  href: https://artifacts.apis.io/armature/authentication/armature-authentication.yml
  title: ''
  type: Authentication
  url: authentication/armature-authentication.yml
- group: agent
  href: https://artifacts.apis.io/armature/skills/armature-agent-review.md
  title: ''
  type: AgentSkill
  url: skills/armature-agent-review.md
- group: design
  href: https://artifacts.apis.io/armature/conventions/armature-conventions.yml
  title: ''
  type: Conventions
  url: conventions/armature-conventions.yml
- group: design
  href: https://artifacts.apis.io/armature/conformance/armature-conformance.yml
  title: ''
  type: Conformance
  url: conformance/armature-conformance.yml
- group: design
  href: https://artifacts.apis.io/armature/data-model/armature-data-model.yml
  title: ''
  type: DataModel
  url: data-model/armature-data-model.yml
- group: agent
  href: https://artifacts.apis.io/armature/well-known/armature-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/armature-well-known.yml
- group: auth
  href: https://artifacts.apis.io/armature/security/armature-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/armature-domain-security.yml
- group: other
  href: https://artifacts.apis.io/armature/privacy/armature-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/armature-privacy-policy.yml
created: '2026-07-17'
description: Armature is a Y Combinator (Spring 2026) startup building product analytics for AI agent sessions. Instead of tracking clicks in a human UI, Armature captures how users interact with a product through Claude, ChatGPT, Claude Code, Cursor and other agents by way of MCP servers. Drop-in SDKs for TypeScript, Python and Go instrument an MCP server, streaming tool names, timing, outcomes and size-capped previews (with PII and secrets redacted before storage) to Armature, which reconstructs replayable, scored sessions. The platform clusters use cases by volume and pass rate, detects issues ranked by blast radius, and exposes a read-only hosted MCP server so teams can query their own agent-experience analytics from any MCP client. Armature also publishes an open "agent-review" Agent Skill that lets agents submit compact, privacy-safe experience reports about the software flows they use.
image: https://mcp.armature.tech/frontend/assets/armature-icon.svg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.armature.tech over HTTP; 6 tools listed.
  name: Armature MCP Server
  slug: armature
modified: '2026-07-18'
name: Armature
nav: Providers
network: true
overview: 'Armature is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agent Experience, MCP, Analytics, and Observability.


  Armature''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, authentication, and 16 more developer resources.'
random_paper: 7
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 15.1
      score: 14.7
      weight: 0.15
    base: 26.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.61
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 69.0
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 26.6
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/armature/armature-2026-07-25T201219.png
security:
- kind: authentication
  name: Armature Authentication
  slug: armature-authentication
  summary_line: oauth2/http · 3 schemes
- kind: domain-security
  name: Armature Domain Security
  slug: armature-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: agent-review
  slug: armature-agent-review
slug: armature
tags:
- Company
- Agent Experience
- MCP
- Analytics
- Observability
- AI Agents
- Product Analytics
- Developer Tools
website: https://www.armature.tech/
---
