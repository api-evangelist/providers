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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference not publicly available; no machine‑readable contract discovered.
  name: Antevo API
  slug: antevo-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/antevo-ch/mcp/antevo-ch-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/antevo-ch-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/antevo-ch/llms/antevo-ch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/antevo-ch-llms.txt
- group: agent
  href: https://artifacts.apis.io/antevo-ch/well-known/antevo-ch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/antevo-ch-well-known.yml
- group: other
  href: https://artifacts.apis.io/antevo-ch/hosts/antevo-ch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/antevo-ch-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://wealth.antevo.ch/sign-up
- group: auth
  href: https://artifacts.apis.io/antevo-ch/security/antevo-ch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/antevo-ch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://antevo.ch/
- group: docs
  title: ''
  type: Documentation
  url: https://antevo.ch/mcp
- group: operate
  title: ''
  type: Support
  url: https://antevo.ch/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ANTEVO-CH
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://antevo.ch/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://antevo.ch/policies/terms-of-use
- group: commercial
  href: https://artifacts.apis.io/antevo-ch/terms/antevo-ch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/antevo-ch-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/antevo-ch/privacy/antevo-ch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/antevo-ch-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/antevo-ch/eligibility/antevo-ch-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/antevo-ch-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/antevo-ch/ai-preferences/antevo-ch-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/antevo-ch-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/antevo-ch/data-license/antevo-ch-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/antevo-ch-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/antevo-ch/plugins
coverage:
  checked: '2026-10-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found on any discovered host.
  evidence:
  - status: 404
    url: https://api.antevo.ch/openapi.json
  - status: 404
    url: https://antevo.ch/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Antevo provides intelligence and data integration for wealth management, helping advisors and family offices monitor brand, market, and regulatory developments. The platform offers a suite of tools, including MCP servers for AI assistants, a CLI, and a web portal that aggregates public intelligence with client‑specific context. It emphasizes Swiss‑hosted security and privacy, serving clients from Zurich.
image: https://antevo.ch/assets/antevo-og.jpg
layout: provider
modified: '2026-10-29'
name: antevo-ch
nav: Providers
network: true
overview: 'antevo-ch is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wealth, Data Integration, AI Assistant, and Swiss.


  antevo-ch''s developer surface includes signup flow, documentation, support, and 15 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 17.9
      score: 16.3
      weight: 0.15
    base: 19.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.61
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.2
    discoverability: 66.7
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/antevo-ch/antevo-ch-2026-11-03T120853.png
security:
- kind: domain-security
  name: antevo-ch Domain Security
  slug: antevo-ch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: antevo-ch
tags:
- Company
- Wealth
- Data Integration
- AI Assistant
- Swiss
website: https://antevo.ch/
---
