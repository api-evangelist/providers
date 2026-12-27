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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Programmatic access to Aristotle, Harmonic's formal reasoning agent. Over HTTPS with an API key, submit Lean 4 proofs with `sorry` placeholders, natural-language math problems, or LaTeX papers; Aristo
  name: Aristotle API
  slug: aristotle-api
- baseURL: https://aristotle.harmonic.fun
  baseurl_source: declared
  description: Harmonic API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-09); not the provider's own document.
  name: Harmonic API
  slug: harmonic-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/harmonic/rules/harmonic-rules.yml
  title: ''
  type: Spectral
  url: rules/harmonic-rules.yml
- group: design
  href: https://artifacts.apis.io/harmonic/vocabulary/harmonic-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/harmonic-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/harmonic/lifecycle/harmonic-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/harmonic-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/harmonic/conformance/harmonic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/harmonic-conformance.yml
- group: other
  href: https://artifacts.apis.io/harmonic/a2a/harmonic-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/harmonic-a2a.yml
- group: agent
  href: https://artifacts.apis.io/harmonic/mcp/harmonic-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/harmonic-mcp.yml
- group: agent
  href: https://artifacts.apis.io/harmonic/well-known/harmonic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/harmonic-well-known.yml
- group: other
  href: https://artifacts.apis.io/harmonic/hosts/harmonic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/harmonic-hosts.yml
- group: build
  href: https://artifacts.apis.io/harmonic/integrations/harmonic-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/harmonic-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/harmonic/vendors/harmonic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/harmonic-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.harmonic.fun/
- group: company
  title: ''
  type: Newsroom
  url: https://www.harmonic.fun/news/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.harmonic.fun/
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
coverage:
  checked: '2026-12-09'
  detail: Documentation pages are served as JavaScript‑rendered shells with no machine‑readable OpenAPI spec.
  evidence:
  - status: 404
    url: https://docs.harmonic.fun/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: 'Harmonic is a Palo Alto AI lab building Mathematical Superintelligence (MSI) — AI that reasons with rigorous, verifiable logic rather than statistical pattern matching. Its flagship product, Aristotle, is a formal reasoning agent that uses Lean 4 to prove and formally verify graduate- and research-level problems in mathematics and software. Developers access Aristotle through the Aristotle API (https://aristotle.harmonic.fun) and the official Python SDK/CLI (aristotlelib): submit Lean 4 proof files with `sorry` placeholders, plain English math problems, or LaTeX research papers, and Aristotle attempts to complete, formalize, and formally verify them — running autonomously for up to 24 hours on larger tasks and returning only formally checked results. Harmonic was co-founded by Vlad Tenev (co-founder of Robinhood) and Tudor Achim, and is backed by Kleiner Perkins.'
image: https://www.harmonic.fun/images/harmonic-blue.svg
layout: provider
modified: '2026-07-19'
name: Harmonic
nav: Providers
network: true
overview: 'Harmonic is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Mathematics, Formal Verification, and Theorem Proving.


  The Harmonic catalog on APIs.io includes 1 Spectral governance ruleset.


  Harmonic''s developer surface includes documentation, signup flow, engineering blog, authentication, CLI, changelog, and 28 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Harmonic API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: harmonic-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 34.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.09
  coverage:
    artifact_dirs: 29
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 37.2
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 41.9
    discoverability: 73.3
    operational_transparency: 40.5
  previous_composite: 35.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: third-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
  summary_line: TLSv1.3 · HSTS · DMARC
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
