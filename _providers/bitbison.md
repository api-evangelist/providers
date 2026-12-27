---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- description: API for Bitbison platform
  name: Bitbison API
  slug: bitbison-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/bitbison/plans/bitbison-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bitbison-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/bitbison/security/bitbison-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/bitbison-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bitbison/well-known/bitbison-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bitbison-security.txt
- group: agent
  href: https://artifacts.apis.io/bitbison/well-known/bitbison-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bitbison-well-known.yml
- group: other
  href: https://artifacts.apis.io/bitbison/hosts/bitbison-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bitbison-hosts.yml
- group: other
  href: https://artifacts.apis.io/bitbison/vendors/bitbison-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bitbison-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bitbison.io/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://bitbison.io/pricing/
- group: start
  title: ''
  type: Login
  url: https://bitbison.io/signin/
- group: company
  title: ''
  type: Blog
  url: https://bitbison.io/blog/
- group: auth
  href: https://artifacts.apis.io/bitbison/security/bitbison-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bitbison-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bitbison/security/bitbison-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitbison-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bitbison.io
coverage:
  checked: '2026-12-11'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found on discovered hosts.
  evidence:
  - status: 0
    url: https://api.bitbison.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-10'
description: Bitbison provides end‑to‑end software supply chain security for development teams and automated agents. It scans every package before installation and monitors builds, source code, and releases to block malicious code, vulnerable dependencies, and supply‑chain attacks. The platform offers Code and Build products that integrate with CI/CD pipelines, providing real‑time policy enforcement, vulnerability remediation, and detailed reporting for compliance and risk management.
image: https://bitbison.io/img/og/home.png
layout: provider
modified: '2026-12-10'
name: Bitbison
nav: Providers
network: true
overview: 'Bitbison is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software Security, Supply Chain, DevOps, CI/CD, and Open Source.


  Bitbison''s developer surface includes pricing, engineering blog, and 11 more developer resources.'
plans:
- name: Bitbison Plans Pricing
  plan_count: 3
  slug: bitbison-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 19.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.41
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 67.9
    operational_transparency: 9.5
  previous_composite: 19.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bitbison Domain Security
  slug: bitbison-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bitbison Vulnerability Disclosure
  slug: bitbison-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bitbison
tags:
- Software Security
- Supply Chain
- DevOps
- CI/CD
- Open Source
website: https://bitbison.io
---
