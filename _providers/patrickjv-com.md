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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP endpoint discovered at /mcp (requires POST)
  name: MCP API
  slug: mcp-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/patrickjv-com/security/patrickjv-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/patrickjv-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/patrickjv-com/llms/patrickjv-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/patrickjv-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/patrickjv-com/well-known/patrickjv-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/patrickjv-com-security.txt
- group: agent
  href: https://artifacts.apis.io/patrickjv-com/well-known/patrickjv-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/patrickjv-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/patrickjv-com/hosts/patrickjv-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/patrickjv-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/patrickjv-com/vendors/patrickjv-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/patrickjv-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/patrickjv-com/security/patrickjv-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/patrickjv-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/patrickjv-com/security/patrickjv-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/patrickjv-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://patrickjv.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/in/patrickvieira/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/PVieira04
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://patrickjv.com/privacy
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is published; only an MCP endpoint (POST‑only) exists.
  evidence:
  - status: 405
    url: https://patrickjv.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Patrick Vieira is an AI Platform Engineer based in London who designs and runs the architecture, infrastructure, identity and security foundations for engineering teams. He builds internal developer platforms for AI‑assisted delivery, agent execution and evaluation platforms, passkey and verifiable‑credential identity systems, and on‑premises speech intelligence pipelines. His work emphasizes trustworthy AI‑generated code through spec‑first development, automated testing, and cross‑vendor adversarial review. He also contributes extensive open‑source tooling, architecture decision records, and infrastructure‑as‑code across Cloudflare, AWS and Microsoft 365, supporting small teams to ship like large ones.
image: https://patrickjv.com/og-card.jpg
layout: provider
modified: '2026-11-20'
name: Patrick Vieira
nav: Providers
network: true
overview: 'Patrick Vieira is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include WebAuthn, did:web, Verifiable Credentials, Passkeys, and Identity.


  Patrick Vieira''s developer surface includes GitHub presence and 11 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 11.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.69
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Patrick Vieira Domain Security
  slug: patrickjv-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Patrick Vieira Vulnerability Disclosure
  slug: patrickjv-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: patrickjv-com
tags:
- WebAuthn
- did:web
- Verifiable Credentials
- Passkeys
- Identity
- Security
website: https://patrickjv.com/
---
