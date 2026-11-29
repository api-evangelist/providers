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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: platform
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.6
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: Programmatic access to Aristotle, Harmonic's formal reasoning agent. Over HTTPS with an API key, submit Lean 4 proofs with `sorry` placeholders, natural-language math problems, or LaTeX papers; Aristo
  name: Aristotle API
  slug: aristotle-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.harmonic.fun
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aristotle.harmonic.fun
- group: start
  title: ''
  type: SignUp
  url: https://aristotle.harmonic.fun/auth/login?screen_hint=signup
- group: start
  title: ''
  type: Login
  url: https://aristotle.harmonic.fun/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aristotle.harmonic.fun/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aristotle.harmonic.fun/privacy
- group: company
  title: ''
  type: Blog
  url: https://harmonic.fun/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/harmonic-ai
- group: auth
  href: https://artifacts.apis.io/harmonic/authentication/harmonic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/harmonic-authentication.yml
- group: build
  href: https://artifacts.apis.io/harmonic/packages/harmonic-packages.yml
  title: ''
  type: Packages
  url: packages/harmonic-packages.yml
- group: build
  href: https://artifacts.apis.io/harmonic/packages/harmonic-packages.yml
  title: ''
  type: SDKs
  url: packages/harmonic-packages.yml
- group: build
  href: https://artifacts.apis.io/harmonic/cli/harmonic-cli.yml
  title: ''
  type: CLI
  url: cli/harmonic-cli.yml
- group: agent
  href: https://artifacts.apis.io/harmonic/mcp/harmonic-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/harmonic-mcp.yml
- group: agent
  href: https://artifacts.apis.io/harmonic/llms/harmonic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/harmonic-llms.txt
- group: design
  href: https://artifacts.apis.io/harmonic/conventions/harmonic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/harmonic-conventions.yml
- group: operate
  href: https://artifacts.apis.io/harmonic/changelog/harmonic-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/harmonic-changelog.yml
- group: design
  href: https://artifacts.apis.io/harmonic/lifecycle/harmonic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/harmonic-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/harmonic/security/harmonic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harmonic-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/harmonic/terms/harmonic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/harmonic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/harmonic/privacy/harmonic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/harmonic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/harmonic/eligibility/harmonic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/harmonic-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/harmonic/ai-preferences/harmonic-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/harmonic-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/harmonic/data-license/harmonic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/harmonic-data-license.yml
created: '2026-07-17'
description: 'Harmonic is a Palo Alto AI lab building Mathematical Superintelligence (MSI) — AI that reasons with rigorous, verifiable logic rather than statistical pattern matching. Its flagship product, Aristotle, is a formal reasoning agent that uses Lean 4 to prove and formally verify graduate- and research-level problems in mathematics and software. Developers access Aristotle through the Aristotle API (https://aristotle.harmonic.fun) and the official Python SDK/CLI (aristotlelib): submit Lean 4 proof files with `sorry` placeholders, plain English math problems, or LaTeX research papers, and Aristotle attempts to complete, formalize, and formally verify them — running autonomously for up to 24 hours on larger tasks and returning only formally checked results. Harmonic was co-founded by Vlad Tenev (co-founder of Robinhood) and Tudor Achim, and is backed by Kleiner Perkins.'
image: https://www.harmonic.fun/images/harmonic-blue.svg
layout: provider
mcp_servers:
- description: Harmonic does not (as of this pass) publish an official MCP server for the Aristotle API. A working community MCP server, lean-aristotle-mcp (maintained by GitHub user septract), wraps the Aristotle c
  name: Harmonic MCP Server
  slug: lean-aristotle-mcp
modified: '2026-07-19'
name: Harmonic
nav: Providers
network: true
overview: 'Harmonic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Mathematics, Formal Verification, and Theorem Proving.


  Harmonic''s developer surface includes signup flow, engineering blog, authentication, CLI, changelog, and 18 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 15.1
      score: 12.7
      weight: 0.15
    base: 24.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.34
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 37.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 38.1
    discoverability: 71.7
    operational_transparency: 19.0
  previous_composite: 24.3
  provenance:
    mcp: third-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/harmonic/harmonic-2026-07-25T220710.png
security:
- kind: authentication
  name: Harmonic Authentication
  slug: harmonic-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Harmonic Domain Security
  slug: harmonic-domain-security
  summary_line: TLSv1.2 · DMARC
slug: harmonic
tags:
- Company
- Artificial Intelligence
- Mathematics
- Formal Verification
- Theorem Proving
- Lean
- Machine Reasoning
- Developer Tools
website: https://www.harmonic.fun
---
