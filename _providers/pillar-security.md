---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Runtime protection API used by the official pillar-security Python SDK to scan LLM inputs and outputs for prompt injection, data leakage and other AI threats before and after model calls. Authenticate
  name: Pillar Security Protect API
  slug: pillar-security-protect-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/pillar-security/authentication/pillar-security-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pillar-security-authentication.yml
- group: design
  href: https://artifacts.apis.io/pillar-security/lifecycle/pillar-security-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pillar-security-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/pillar-security/well-known/pillar-security-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pillar-security-well-known.yml
- group: other
  href: https://artifacts.apis.io/pillar-security/hosts/pillar-security-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pillar-security-hosts.yml
- group: other
  href: https://artifacts.apis.io/pillar-security/vendors/pillar-security-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pillar-security-vendors.yml
- group: build
  href: https://artifacts.apis.io/pillar-security/packages/pillar-security-packages.yml
  title: ''
  type: SDKs
  url: packages/pillar-security-packages.yml
- group: build
  href: https://artifacts.apis.io/pillar-security/packages/pillar-security-packages.yml
  title: ''
  type: Packages
  url: packages/pillar-security-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pillar.security/
- group: auth
  href: https://artifacts.apis.io/pillar-security/security/pillar-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pillar-security-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pillar.security/
- group: company
  title: ''
  type: Blog
  url: https://www.pillar.security/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.pillar.security/newsroom
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pillar.security/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pillar.security/terms-of-use
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pillar.security/
- group: company
  title: ''
  type: Partners
  url: https://www.pillar.security/partners
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pillar-security
- group: start
  title: ''
  type: Login
  url: https://app.pillar.security/
coverage:
  checked: '2026-12-09'
  detail: Every docs.pillar.security path (including /llms.txt and /openapi.json) 302s to a customer login, and the docs MCP at docs.pillar.security/mcp answers 401 behind OAuth, so the only readable API evidence is the official pillar-security PyPI SDK (Bearer auth to api.pillar.security/api/v1/protect).
  evidence:
  - status: 302
    url: https://docs.pillar.security/
  - status: 401
    url: https://docs.pillar.security/mcp
  - status: 404
    url: https://api.pillar.security/openapi.json
  reason: customer-only-docs
  state: gated
created: '2026-12-09'
description: 'Pillar Security is an AI security platform company (Tel Aviv) that secures the agentic workforce across the AI lifecycle: AI discovery and posture management, AI red teaming and attack-surface exposure, runtime guardrails, agentic endpoint protection, and governance and compliance, deployable cloud, self-hosted or hybrid. It ships an official Python SDK that calls its protection API. The site announces that Vanta is acquiring Pillar Security.'
image: https://cdn.prod.website-files.com/6630b67785bd14f3460560d3/67f7b52f776e7636fe358c2f_android-chrome-256%201.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.pillar.security requiring OAuth.
  name: Pillar Security documentation MCP server
  slug: pillar-security-documentation-mcp-server
modified: '2026-12-09'
name: Pillar Security
nav: Providers
network: true
overview: 'Pillar Security is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Security, Artificial Intelligence, Security, and Guardrails.


  Pillar Security''s developer surface includes authentication, engineering blog, documentation, and 15 more developer resources.'
plans:
- name: Pillar Security Plans Pricing
  plan_count: 0
  slug: pillar-security-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Pillar Security Rate Limits
  slug: pillar-security-rate-limits
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 21.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.37
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 70.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Pillar Security Authentication
  slug: pillar-security-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Pillar Security Domain Security
  slug: pillar-security-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: pillar-security
tags:
- Company
- AI Security
- Artificial Intelligence
- Security
- Guardrails
- Red Teaming
- LLM Security
- Agents
website: https://www.pillar.security/
---
