---
access_model:
  confidence: medium
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: documented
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/mypinpal-com/mcp/mypinpal-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/mypinpal-com-hosted-mcp.yml
- group: auth
  href: https://artifacts.apis.io/mypinpal-com/authentication/mypinpal-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mypinpal-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mypinpal-com/scopes/mypinpal-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mypinpal-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/mypinpal-com/errors/mypinpal-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mypinpal-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mypinpal-com/conformance/mypinpal-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mypinpal-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mypinpal-com/llms/mypinpal-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mypinpal-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mypinpal-com/well-known/mypinpal-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mypinpal-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mypinpal-com/hosts/mypinpal-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mypinpal-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/mypinpal-com/security/mypinpal-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mypinpal-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mypinpal.com/
- group: operate
  title: ''
  type: Support
  url: https://mypinpal.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mypinpal.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mypinpal.com/terms
- group: docs
  title: ''
  type: Documentation
  url: https://mypinpal.com/llms.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://mypinpal.com/learn
- group: commercial
  href: https://artifacts.apis.io/mypinpal-com/terms/mypinpal-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mypinpal-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mypinpal-com/privacy/mypinpal-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mypinpal-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mypinpal-com/eligibility/mypinpal-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mypinpal-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mypinpal-com/ai-preferences/mypinpal-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mypinpal-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mypinpal-com/data-license/mypinpal-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mypinpal-com-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable spec found at any discovered host.
  evidence:
  - status: 404
    url: https://mypinpal.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Pinpal, built by Portfoliobox Stockholm AB, offers simple AI‑enabled note‑taking, project, and to‑do apps hosted in the EU. Founded in 2012 in Stockholm, the company serves about 30,000 paying customers, emphasizing privacy, plain‑Markdown data, and no AI training on user content.
image: https://mypinpal.com/og/pinpal.png
layout: provider
modified: '2026-10-29'
name: mypinpal-com
nav: Providers
network: true
overview: 'mypinpal-com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Productivity, Notes, Project, and Sweden.


  mypinpal-com''s developer surface includes authentication, support, documentation, getting-started guide, and 16 more developer resources.'
random_paper: 38
scopes:
- name: mypinpal-com Scopes
  scope_count: 1
  slug: mypinpal-com-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    base: 21.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.78
  coverage:
    artifact_dirs: 18
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mypinpal-com/mypinpal-com-2026-11-03T135940.png
security:
- kind: authentication
  name: mypinpal-com Authentication
  slug: mypinpal-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: mypinpal-com Domain Security
  slug: mypinpal-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mypinpal-com
tags:
- Artificial Intelligence
- Productivity
- Notes
- Project
- Sweden
website: https://mypinpal.com/
---
