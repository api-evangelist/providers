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
    agent_skills: false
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
  score: 24.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server (streamable HTTP, MCP protocol version 2025-06-18, server-sent events supported) that connects Claude, ChatGPT, Cursor, VS Code and other MCP clients to CovaSyn''s '
  name: CovaSyn MCP
  slug: covasyn-mcp
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/covasyn-com/rate-limits/covasyn-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/covasyn-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/covasyn-com/plans/covasyn-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/covasyn-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/covasyn-com/changelog/covasyn-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/covasyn-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/covasyn-com/conventions/covasyn-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/covasyn-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://covasyn.com/en/trust
- group: auth
  title: ''
  type: Security
  url: https://covasyn.com/en/security
- group: auth
  href: https://artifacts.apis.io/covasyn-com/authentication/covasyn-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/covasyn-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/covasyn-com/scopes/covasyn-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/covasyn-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/covasyn-com/lifecycle/covasyn-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/covasyn-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/covasyn-com/conformance/covasyn-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/covasyn-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/covasyn-com/llms/covasyn-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/covasyn-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/covasyn-com/well-known/covasyn-com-workspace-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/covasyn-com-workspace-security.txt
- group: auth
  href: https://artifacts.apis.io/covasyn-com/well-known/covasyn-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/covasyn-com-security.txt
- group: agent
  href: https://artifacts.apis.io/covasyn-com/well-known/covasyn-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/covasyn-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/covasyn-com/hosts/covasyn-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/covasyn-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/covasyn-com/integrations/covasyn-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/covasyn-com-integration-edges.yml
- group: company
  title: ''
  type: Website
  url: https://covasyn.com/
- group: docs
  title: ''
  type: Documentation
  url: https://covasyn.com/en/workshops/guides
- group: company
  title: ''
  type: Blog
  url: https://covasyn.com/en/blog
- group: company
  title: ''
  type: Newsroom
  url: https://covasyn.com/en/news
- group: operate
  title: ''
  type: Changelog
  url: https://covasyn.com/en/updates
- group: commercial
  title: ''
  type: Pricing
  url: https://covasyn.com/en/software/pricing
- group: start
  title: ''
  type: Login
  url: https://workspace.covasyn.com/en/auth/login
- group: operate
  title: ''
  type: Support
  url: https://covasyn.com/en/kontakt
- group: operate
  title: ''
  type: StatusPage
  url: https://covasyn.com/en/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://covasyn.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://covasyn.com/en/privacy
- group: company
  title: ''
  type: About
  url: https://covasyn.com/en/ueber-uns
- group: other
  title: ''
  type: Leadership
  url: https://covasyn.com/en/software/team
- group: agent
  title: ''
  type: MCPServer
  url: https://covasyn.com/en/software/mcp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/covasyn
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/covasyn/
- group: auth
  href: https://artifacts.apis.io/covasyn-com/security/covasyn-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/covasyn-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/covasyn-com/security/covasyn-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/covasyn-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/covasyn-com/security/covasyn-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/covasyn-com-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/covasyn-com/terms/covasyn-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/covasyn-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/covasyn-com/privacy/covasyn-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/covasyn-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/covasyn-com/eligibility/covasyn-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/covasyn-com-eligibility.yml
created: '2026-11-04'
description: CovaSyn GmbH (Leipzig, Germany) provides computational evaluations, pilot projects and software for chemistry, pharma and biotech teams in analytics, quality, development and process work. Its offering spans reviewed service reports, a browser-based molecule Sketcher, free calculators and CovaSyn MCP, an MCP server that connects Claude, ChatGPT and other AI assistants to tested tools for spectra, stability, toxicology (ICH M7), solubility and retrosynthesis, with OAuth sign-in and API keys. Hosted at Hetzner in Germany with data kept in the EU.
image: https://covasyn.com/en/opengraph-image
layout: provider
mcp_servers:
- description: ''
  name: CovaSyn MCP Server
  slug: mcp
modified: '2026-11-04'
name: CovaSyn
nav: Providers
network: true
overview: 'CovaSyn is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Chemistry, Pharma, Biotechnology, and Cheminformatics.


  CovaSyn''s developer surface includes changelog, authentication, documentation, engineering blog, pricing, support, and 32 more developer resources.'
plans:
- name: CovaSyn Plans Pricing
  plan_count: 5
  slug: covasyn-com-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 9
  name: CovaSyn Rate Limits
  slug: covasyn-com-rate-limits
scopes:
- name: CovaSyn Scopes
  scope_count: 2
  slug: covasyn-com-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 46.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.3
      facet: regulatory
      mean: 12.1
      score: 34.1
      weight: 0.15
    base: 42.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.2
  coverage:
    artifact_dirs: 22
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 88.3
    operational_transparency: 71.4
  previous_composite: 46.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CovaSyn Authentication
  slug: covasyn-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: CovaSyn Domain Security
  slug: covasyn-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CovaSyn Vulnerability Disclosure
  slug: covasyn-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: CovaSyn Trust Center
  slug: covasyn-com-trust-center
  summary_line: GDPR
slug: covasyn-com
tags:
- Company
- Chemistry
- Pharma
- Biotechnology
- Cheminformatics
- MCP
- Artificial Intelligence
- Quality and Regulatory
website: https://covasyn.com/
---
