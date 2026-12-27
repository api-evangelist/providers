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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Embed Security platform API providing integration points for SOC automation and security operations.
  name: Embed Security API
  slug: embed-security-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/embed-security/llms/embed-security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/embed-security-llms.txt
- group: other
  href: https://artifacts.apis.io/embed-security/hosts/embed-security-hosts.yml
  title: ''
  type: Hosts
  url: hosts/embed-security-hosts.yml
- group: other
  href: https://artifacts.apis.io/embed-security/vendors/embed-security-vendors.yml
  title: ''
  type: Vendors
  url: vendors/embed-security-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://embedsecurity.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://embedsecurity.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://embedsecurity.com/blog/
- group: auth
  href: https://artifacts.apis.io/embed-security/security/embed-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/embed-security-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://embedsecurity.com/
coverage:
  checked: '2026-12-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec was found despite documentation pages.
  evidence:
  - status: 200
    url: https://embedsecurity.com/platform/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Embed Security provides an AI‑driven Security Operations Center (SOC) platform that augments security teams with agentic AI to investigate alerts, automate detection engineering, and improve threat hunting. Built by experts from Google, Meta, Mandiant and the NSA, the platform integrates with existing SIEM, EDR, identity and cloud tools, delivering transparent, evidence‑backed decisions to CISOs, MSSPs and analysts. It aims to reduce alert fatigue, increase investigation efficiency, and continuously learn from each security incident.
image: https://embedsecurity.com/wp-content/uploads/Embed-Featured-Image.jpg
layout: provider
modified: '2026-12-01'
name: Embed Security
nav: Providers
network: true
overview: 'Embed Security is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Artificial Intelligence, SOC, Threat Hunting, and Detection Engineering.


  Embed Security''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 10.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.38
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Embed Security Domain Security
  slug: embed-security-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: embed-security
tags:
- Security
- Artificial Intelligence
- SOC
- Threat Hunting
- Detection Engineering
website: https://embedsecurity.com/
---
