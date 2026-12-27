---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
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
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server (Streamable HTTP, JSON-RPC 2.0) exposing German, Austrian and EU parliamentary sources as tools: speeches, votes, Drucksachen, MP and MEP profiles, lobby registers'
  name: ParliamentOS MCP Server
  slug: parliamentos-mcp-server
artifact_total: 11
common:
- group: operate
  href: https://artifacts.apis.io/consiliumos-io/rate-limits/consiliumos-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/consiliumos-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/consiliumos-io/plans/consiliumos-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/consiliumos-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/consiliumos-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/consiliumos-io/cli/consiliumos-io-cli.yml
  title: ''
  type: CLI
  url: cli/consiliumos-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/consiliumos-io/changelog/consiliumos-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/consiliumos-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/consiliumos-io/conventions/consiliumos-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/consiliumos-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/Consilium-Intelligence/parliamentos-skills/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/consiliumos-io/authentication/consiliumos-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/consiliumos-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/consiliumos-io/scopes/consiliumos-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/consiliumos-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/consiliumos-io/lifecycle/consiliumos-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/consiliumos-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/consiliumos-io/conformance/consiliumos-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/consiliumos-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/consiliumos-io/llms/consiliumos-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/consiliumos-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/consiliumos-io/well-known/consiliumos-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/consiliumos-io-security.txt
- group: agent
  href: https://artifacts.apis.io/consiliumos-io/well-known/consiliumos-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/consiliumos-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/consiliumos-io/hosts/consiliumos-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/consiliumos-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/consiliumos-io/integrations/consiliumos-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/consiliumos-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/consiliumos-io/vendors/consiliumos-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/consiliumos-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/consiliumos-io/packages/consiliumos-io-packages.yml
  title: ''
  type: SDKs
  url: packages/consiliumos-io-packages.yml
- group: build
  href: https://artifacts.apis.io/consiliumos-io/packages/consiliumos-io-packages.yml
  title: ''
  type: Packages
  url: packages/consiliumos-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/consiliumos-io/security/consiliumos-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/consiliumos-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/consiliumos-io/security/consiliumos-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/consiliumos-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://consiliumos.io/
- group: docs
  title: ''
  type: Documentation
  url: https://consiliumos.io/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://consiliumos.io/mcp
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://consiliumos.io/privacy
- group: start
  title: ''
  type: SignUp
  url: https://consiliumos.io/login?registrieren
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Consilium-Intelligence
- group: operate
  title: ''
  type: Support
  url: https://github.com/Consilium-Intelligence/parliamentos-skills/issues
- group: other
  title: ''
  type: DataResidency
  url: https://consiliumos.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://consiliumos.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://consiliumos.io/privacy
created: '2026-12-24'
description: ConsiliumOS is a German provider (Brandenburg an der Havel) behind ParliamentOS, a source service for parliamentary data from Germany, Austria and the EU for people and language models, delivered through a remote MCP server and a web cockpit. It covers plenary speeches, roll-call votes, printed papers (Drucksachen), legislative procedures, lobby registers, polls, election results and constituency profiles for the Bundestag, the German Landtage, the Austrian Nationalrat, Vienna and Salzburg and the European Parliament. Every result carries a citation ID (Beleg-Kennung) with a proof page and the original document, and a deterministic citation validator issues signed, Ed25519-verifiable check certificates (Prüfscheine) without a language model in the check path.
image: https://consiliumos.io/og-image.png
layout: provider
mcp_servers:
- description: ConsiliumOS runs ParliamentOS, one remote MCP server (Streamable HTTP, JSON-RPC 2.0) hosted as a Supabase Edge Function. It is listed in the official MCP registry as io.consiliumos/parliamentos. An an
  name: ConsiliumOS MCP Server
  slug: io-consiliumos-parliamentos
modified: '2026-12-24'
name: ConsiliumOS
nav: Providers
network: true
overview: 'ConsiliumOS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government, Parliament, Legislation, and Politics.


  ConsiliumOS''s developer surface includes CLI, changelog, authentication, documentation, pricing, signup flow, support, and 24 more developer resources.'
plans:
- name: ConsiliumOS Plans Pricing
  plan_count: 5
  slug: consiliumos-io-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: ConsiliumOS Rate Limits
  slug: consiliumos-io-rate-limits
scopes:
- name: ConsiliumOS Scopes
  scope_count: 2
  slug: consiliumos-io-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 43.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.15
      facet: regulatory
      mean: 13.3
      score: 47.6
      weight: 0.15
    base: 38.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.65
  coverage:
    artifact_dirs: 19
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 85.0
    operational_transparency: 57.1
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 47.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ConsiliumOS Authentication
  slug: consiliumos-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ConsiliumOS Domain Security
  slug: consiliumos-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ConsiliumOS Vulnerability Disclosure
  slug: consiliumos-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: belegen
  slug: consiliumos-io-belegen
  url: https://artifacts.apis.io/consiliumos-io/skills/consiliumos-io-belegen.md
- name: eu-verfahren-belegen
  slug: consiliumos-io-eu-verfahren-belegen
  url: https://artifacts.apis.io/consiliumos-io/skills/consiliumos-io-eu-verfahren-belegen.md
- name: rede-belegen
  slug: consiliumos-io-rede-belegen
  url: https://artifacts.apis.io/consiliumos-io/skills/consiliumos-io-rede-belegen.md
slug: consiliumos-io
tags:
- Company
- Government
- Parliament
- Legislation
- Politics
- Open Data
- MCP
- Citations
- Germany
- Austria
- European Union
website: https://consiliumos.io/
---
