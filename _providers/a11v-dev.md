---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote streamable-HTTP Model Context Protocol server for searching and inspecting open-source audio plugins (search_plugins, get_plugin) anonymously, and for submitting and tracking a plugin repositor
  name: Audio Plugin Soko-kun MCP Server
  slug: audio-plugin-soko-kun-mcp
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/a11v-dev/rate-limits/a11v-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/a11v-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/a11v-dev/plans/a11v-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/a11v-dev-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/a11v-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/a11v-dev/changelog/a11v-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/a11v-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/a11v-dev/conventions/a11v-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/a11v-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/a11v-dev/conventions/a11v-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/a11v-dev-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://audio-soko-kun.a11v.dev/report?lang=en
- group: auth
  href: https://artifacts.apis.io/a11v-dev/security/a11v-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/a11v-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/a11v-dev/authentication/a11v-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/a11v-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/a11v-dev/lifecycle/a11v-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/a11v-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/a11v-dev/conformance/a11v-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/a11v-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/a11v-dev/llms/a11v-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/a11v-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/a11v-dev/mcp/a11v-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/a11v-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/a11v-dev/well-known/a11v-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/a11v-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/a11v-dev/hosts/a11v-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/a11v-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/a11v-dev/integrations/a11v-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/a11v-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/a11v-dev/vendors/a11v-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/a11v-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/a11v-dev/packages/a11v-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/a11v-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/a11v-dev/packages/a11v-dev-packages.yml
  title: ''
  type: Packages
  url: packages/a11v-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/a11v-dev/security/a11v-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/a11v-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://audio-soko-kun.a11v.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://audio-soko-kun.a11v.dev/submit?lang=en
- group: start
  title: ''
  type: GettingStarted
  url: https://audio-soko-kun.a11v.dev/about?lang=en
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AllegroMoltoV
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/AllegroMoltoV/audio-plugin-soko-kun
- group: operate
  title: ''
  type: Support
  url: https://audio-soko-kun.a11v.dev/report?lang=en
- group: commercial
  title: ''
  type: TermsOfService
  url: https://audio-soko-kun.a11v.dev/terms?lang=en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://audio-soko-kun.a11v.dev/privacy?lang=en
- group: commercial
  title: ''
  type: Pricing
  url: https://a11v.dev/audio-soko-kun
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://audio-soko-kun.a11v.dev/privacy?lang=en
created: '2026-12-24'
description: Audio Plugin Soko-kun (音のプラグイン倉庫くん) is an independent, unofficial, MCP-first registry of open-source audio plugins in VST 3, CLAP, LV2 and Audio Unit formats, built by the individual developer AllegroMoltoV as part of the a11v lab software research practice. It hosts no files; it links to authors' immutable GitHub Releases that pass automated checks for build provenance attestations, archive inspection, macOS notarization and MalwareBazaar lookups. People search the catalog on the web and AI agents search, inspect and submit plugins over a remote streamable-HTTP MCP server, with GitHub sign-in required only for submission.
image: https://audio-soko-kun.a11v.dev/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at audio-soko-kun.a11v.dev over streamable HTTP requiring OAuth; 4 tools listed.
  name: Audio Plugin Soko-kun MCP Server
  slug: audio-plugin-soko-kun
modified: '2026-12-24'
name: Audio Plugin Soko-kun
nav: Providers
network: true
overview: 'Audio Plugin Soko-kun is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Audio Plugins, MCP, Plugin Registry, Music Production, and Open Source.


  Audio Plugin Soko-kun''s developer surface includes changelog, authentication, documentation, getting-started guide, support, pricing, and 24 more developer resources.'
plans:
- name: Audio Plugin Soko-kun Plans Pricing
  plan_count: 1
  slug: a11v-dev-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 2
  name: Audio Plugin Soko-kun Rate Limits
  slug: a11v-dev-rate-limits
score:
  band: thin
  composite: 37.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 15.1
      score: 32.4
      weight: 0.15
    base: 34.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.23
  coverage:
    artifact_dirs: 17
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 75.0
    operational_transparency: 47.6
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Audio Plugin Soko-kun Authentication
  slug: a11v-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Audio Plugin Soko-kun Domain Security
  slug: a11v-dev-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Audio Plugin Soko-kun Vulnerability Disclosure
  slug: a11v-dev-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 1
skills:
- name: audio-plugin-dev
  slug: a11v-dev-audio-plugin-dev
  url: https://artifacts.apis.io/a11v-dev/skills/a11v-dev-audio-plugin-dev.md
slug: a11v-dev
tags:
- Audio Plugins
- MCP
- Plugin Registry
- Music Production
- Open Source
- Software Supply Chain
website: https://audio-soko-kun.a11v.dev/
---
